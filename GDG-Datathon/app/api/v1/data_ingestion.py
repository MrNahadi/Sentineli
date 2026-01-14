"""
API endpoints for satellite data ingestion.
"""

from datetime import datetime, timedelta
from typing import Dict, List, Optional
from fastapi import APIRouter, HTTPException, Depends, BackgroundTasks
from pydantic import BaseModel, Field

from app.services.data_ingestion import (
    SatelliteDataIngestionService, 
    DataSource, 
    SatelliteDataPoint,
    create_satellite_data_service
)
from app.services.data_validation import (
    DataValidationService,
    ValidationResult,
    DataQuality,
    create_data_validation_service
)

router = APIRouter()


class IngestionRequest(BaseModel):
    """Request model for data ingestion."""
    start_date: datetime = Field(..., description="Start date for data retrieval")
    end_date: datetime = Field(..., description="End date for data retrieval")
    sources: Optional[List[DataSource]] = Field(
        default=None, 
        description="Specific data sources to ingest (if None, ingest all)"
    )


class IngestionStatus(BaseModel):
    """Response model for ingestion status."""
    status: str
    message: str
    total_points: int
    sources_processed: List[str]
    start_time: datetime
    end_time: Optional[datetime] = None


class ValidationSummary(BaseModel):
    """Response model for validation results."""
    is_valid: bool
    quality_score: float
    quality_level: str
    issues: List[str]
    freshness_hours: Optional[float] = None
    gap_filled: bool = False


class ValidatedIngestionResponse(BaseModel):
    """Response model for validated data ingestion."""
    status: str
    message: str
    total_points: int
    sources_processed: List[str]
    validation_summary: Dict[str, ValidationSummary]
    start_time: datetime
    end_time: Optional[datetime] = None
    """Response model for satellite data points."""
    source: str
    timestamp: datetime
    latitude: float
    longitude: float
    value: float
    resolution_km: float
    county: str
    quality_flag: str


@router.post("/ingest", response_model=IngestionStatus)
async def trigger_data_ingestion(
    request: IngestionRequest,
    background_tasks: BackgroundTasks,
    service: SatelliteDataIngestionService = Depends(create_satellite_data_service)
):
    """
    Trigger satellite data ingestion for specified date range and sources.
    
    This endpoint initiates data ingestion from satellite sources including:
    - CHIRPS rainfall data (5km resolution)
    - Sentinel-2 NDVI data (10m resolution)
    - ERA5-Land soil moisture data (9km resolution)
    
    Data is filtered for target counties: Nakuru, Nyandarua, Narok, Kajiado.
    """
    try:
        # Validate date range
        if request.end_date < request.start_date:
            raise HTTPException(
                status_code=400, 
                detail="End date must be after start date"
            )
        
        # Limit date range to prevent excessive API calls
        max_days = 30
        if (request.end_date - request.start_date).days > max_days:
            raise HTTPException(
                status_code=400,
                detail=f"Date range cannot exceed {max_days} days"
            )
        
        start_time = datetime.utcnow()
        
        # If specific sources requested, ingest only those
        if request.sources:
            results = {}
            for source in request.sources:
                if source == DataSource.CHIRPS:
                    data = await service.ingest_chirps_rainfall(
                        request.start_date, request.end_date
                    )
                elif source == DataSource.SENTINEL2:
                    data = await service.ingest_sentinel2_ndvi(
                        request.start_date, request.end_date
                    )
                elif source == DataSource.ERA5_LAND:
                    data = await service.ingest_era5_soil_moisture(
                        request.start_date, request.end_date
                    )
                else:
                    continue
                results[source] = data
        else:
            # Ingest from all sources
            results = await service.ingest_all_sources(
                request.start_date, request.end_date
            )
        
        end_time = datetime.utcnow()
        total_points = sum(len(points) for points in results.values())
        sources_processed = [source.value for source in results.keys()]
        
        return IngestionStatus(
            status="completed",
            message=f"Successfully ingested {total_points} data points",
            total_points=total_points,
            sources_processed=sources_processed,
            start_time=start_time,
            end_time=end_time
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Data ingestion failed: {str(e)}"
        )


@router.get("/status")
async def get_ingestion_status():
    """
    Get current status of data ingestion system.
    
    Returns information about data freshness and system health.
    """
    try:
        # In production, this would check actual database for latest data
        current_time = datetime.utcnow()
        
        # Simulate checking data freshness (6-hour requirement)
        last_update = current_time - timedelta(hours=2)  # Simulate recent update
        data_freshness_hours = (current_time - last_update).total_seconds() / 3600
        
        is_fresh = data_freshness_hours <= 6.0
        
        return {
            "status": "healthy" if is_fresh else "stale",
            "last_update": last_update,
            "data_freshness_hours": round(data_freshness_hours, 2),
            "is_within_6hour_requirement": is_fresh,
            "target_counties": ["Nakuru", "Nyandarua", "Narok", "Kajiado"],
            "supported_sources": [source.value for source in DataSource]
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to get ingestion status: {str(e)}"
        )


@router.get("/data/{source}")
async def get_recent_data(
    source: DataSource,
    county: Optional[str] = None,
    hours: int = 24
):
    """
    Retrieve recent satellite data for a specific source.
    
    Args:
        source: Satellite data source (chirps, sentinel2, era5_land)
        county: Optional county filter (Nakuru, Nyandarua, Narok, Kajiado)
        hours: Number of recent hours to retrieve (1-168 hours)
    """
    try:
        # In production, this would query the actual database
        # For now, simulate recent data retrieval
        
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(hours=hours)
        
        service = create_satellite_data_service()
        
        # Get data based on source
        if source == DataSource.CHIRPS:
            data_points = await service.ingest_chirps_rainfall(start_date, end_date)
        elif source == DataSource.SENTINEL2:
            data_points = await service.ingest_sentinel2_ndvi(start_date, end_date)
        elif source == DataSource.ERA5_LAND:
            data_points = await service.ingest_era5_soil_moisture(start_date, end_date)
        else:
            raise HTTPException(status_code=400, detail="Invalid data source")
        
        # Filter by county if specified
        if county:
            county_title = county.title()
            data_points = [
                point for point in data_points 
                if point.county.lower() == county.lower()
            ]
        
        # Convert to response format
        response_data = [
            DataPoint(
                source=point.source.value,
                timestamp=point.timestamp,
                latitude=point.latitude,
                longitude=point.longitude,
                value=point.value,
                resolution_km=point.resolution_km,
                county=point.county,
                quality_flag=point.quality_flag
            )
            for point in data_points
        ]
        
        await service.close()
        
        return {
            "source": source.value,
            "county_filter": county,
            "time_range_hours": hours,
            "total_points": len(response_data),
            "data": response_data[:100]  # Limit response size
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve data: {str(e)}"
        )


@router.get("/counties")
async def get_target_counties():
    """
    Get list of target counties with their geographic boundaries.
    """
    from app.services.data_ingestion import SatelliteDataIngestionService
    
    counties_info = []
    for county_key, bounds in SatelliteDataIngestionService.TARGET_COUNTIES.items():
        counties_info.append({
            "name": bounds.county_name,
            "key": county_key,
            "bounds": {
                "min_latitude": bounds.min_lat,
                "max_latitude": bounds.max_lat,
                "min_longitude": bounds.min_lon,
                "max_longitude": bounds.max_lon
            }
        })
    
    return {
        "target_counties": counties_info,
        "total_counties": len(counties_info)
    }


@router.post("/ingest/validated", response_model=ValidatedIngestionResponse)
async def trigger_validated_data_ingestion(
    request: IngestionRequest,
    service: SatelliteDataIngestionService = Depends(create_satellite_data_service),
    validation_service: DataValidationService = Depends(create_data_validation_service)
):
    """
    Trigger satellite data ingestion with comprehensive validation and quality checks.
    
    This endpoint includes:
    - Data freshness validation (6-hour requirement)
    - Data quality assessment
    - Gap filling with interpolation
    - Exponential backoff retry logic
    """
    try:
        # Validate date range
        if request.end_date < request.start_date:
            raise HTTPException(
                status_code=400, 
                detail="End date must be after start date"
            )
        
        # Limit date range to prevent excessive API calls
        max_days = 7  # Reduced for validation testing
        if (request.end_date - request.start_date).days > max_days:
            raise HTTPException(
                status_code=400,
                detail=f"Date range cannot exceed {max_days} days for validated ingestion"
            )
        
        start_time = datetime.utcnow()
        
        # Ingest with validation
        results = await service.ingest_all_sources_with_validation(
            request.start_date, request.end_date, validation_service
        )
        
        end_time = datetime.utcnow()
        
        # Process validation results
        validation_summary = {}
        total_points = 0
        sources_processed = []
        
        for source, (data_points, validation_result) in results.items():
            total_points += len(data_points)
            sources_processed.append(source.value)
            
            if validation_result:
                # Combine all validation issues
                all_issues = []
                if validation_result['freshness'].issues:
                    all_issues.extend(validation_result['freshness'].issues)
                if validation_result['quality'].issues:
                    all_issues.extend(validation_result['quality'].issues)
                if validation_result['gap_filling'].issues:
                    all_issues.extend(validation_result['gap_filling'].issues)
                
                # Use the worst quality score among all validations
                min_quality_score = min(
                    validation_result['freshness'].quality_score,
                    validation_result['quality'].quality_score,
                    validation_result['gap_filling'].quality_score
                )
                
                validation_summary[source.value] = ValidationSummary(
                    is_valid=validation_result['overall_valid'],
                    quality_score=min_quality_score,
                    quality_level=validation_result['quality'].quality_level.value,
                    issues=all_issues,
                    freshness_hours=validation_result['freshness'].freshness_hours,
                    gap_filled=validation_result['gaps_filled']
                )
            else:
                validation_summary[source.value] = ValidationSummary(
                    is_valid=False,
                    quality_score=0.0,
                    quality_level=DataQuality.INVALID.value,
                    issues=["Ingestion failed"],
                    gap_filled=False
                )
        
        return ValidatedIngestionResponse(
            status="completed",
            message=f"Successfully ingested and validated {total_points} data points",
            total_points=total_points,
            sources_processed=sources_processed,
            validation_summary=validation_summary,
            start_time=start_time,
            end_time=end_time
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Validated data ingestion failed: {str(e)}"
        )


@router.post("/validate")
async def validate_existing_data(
    source: DataSource,
    hours: int = 24,
    validation_service: DataValidationService = Depends(create_data_validation_service)
):
    """
    Validate existing satellite data for quality and freshness.
    
    Args:
        source: Data source to validate
        hours: Hours of recent data to validate
    """
    try:
        # Get recent data (this would normally come from database)
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(hours=hours)
        
        ingestion_service = create_satellite_data_service()
        
        # Get data based on source
        if source == DataSource.CHIRPS:
            data_points = await ingestion_service.ingest_chirps_rainfall(start_date, end_date)
        elif source == DataSource.SENTINEL2:
            data_points = await ingestion_service.ingest_sentinel2_ndvi(start_date, end_date)
        elif source == DataSource.ERA5_LAND:
            data_points = await ingestion_service.ingest_era5_soil_moisture(start_date, end_date)
        else:
            raise HTTPException(status_code=400, detail="Invalid data source")
        
        # Validate data
        freshness_result = await validation_service.validate_data_freshness(data_points, source)
        quality_result = await validation_service.validate_data_quality(data_points)
        
        await ingestion_service.close()
        
        return {
            "source": source.value,
            "data_points_count": len(data_points),
            "validation_time": datetime.utcnow(),
            "freshness_validation": {
                "is_valid": freshness_result.is_valid,
                "quality_score": freshness_result.quality_score,
                "quality_level": freshness_result.quality_level.value,
                "freshness_hours": freshness_result.freshness_hours,
                "issues": freshness_result.issues
            },
            "quality_validation": {
                "is_valid": quality_result.is_valid,
                "quality_score": quality_result.quality_score,
                "quality_level": quality_result.quality_level.value,
                "issues": quality_result.issues
            }
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Data validation failed: {str(e)}"
        )