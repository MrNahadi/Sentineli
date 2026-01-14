"""
Satellite data ingestion service for Agri-Nexa platform.

This module handles the retrieval and processing of satellite data from multiple sources:
- CHIRPS rainfall data (5km resolution)
- Sentinel-2 NDVI data (10m resolution) 
- ERA5-Land soil moisture data (9km resolution)

Geographic filtering is applied for target counties: Nakuru, Nyandarua, Narok, Kajiado.
"""

import asyncio
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
from enum import Enum

import httpx
import numpy as np

from app.core.config import settings

logger = logging.getLogger(__name__)


class DataSource(Enum):
    """Enumeration of supported satellite data sources."""
    CHIRPS = "chirps"
    SENTINEL2 = "sentinel2"
    ERA5_LAND = "era5_land"


@dataclass
class SatelliteDataPoint:
    """Represents a single satellite data measurement."""
    source: DataSource
    timestamp: datetime
    latitude: float
    longitude: float
    value: float
    resolution_km: float
    county: str
    quality_flag: str = "good"


@dataclass
class GeographicBounds:
    """Geographic boundaries for target counties in Kenya."""
    min_lat: float
    max_lat: float
    min_lon: float
    max_lon: float
    county_name: str


class SatelliteDataIngestionService:
    """Service for ingesting satellite data from multiple sources."""
    
    # Target counties with approximate geographic bounds
    TARGET_COUNTIES = {
        "nakuru": GeographicBounds(-1.2, -0.2, 35.8, 36.8, "Nakuru"),
        "nyandarua": GeographicBounds(-0.8, -0.3, 36.2, 36.8, "Nyandarua"),
        "narok": GeographicBounds(-1.9, -0.8, 35.2, 36.2, "Narok"),
        "kajiado": GeographicBounds(-3.0, -1.0, 36.0, 37.5, "Kajiado")
    }
    
    def __init__(self, validation_service=None):
        """Initialize the satellite data ingestion service."""
        self.client = httpx.AsyncClient(timeout=30.0)
        self.validation_service = validation_service
        self.base_urls = {
            DataSource.CHIRPS: "https://data.chc.ucsb.edu/products/CHIRPS-2.0/global_daily/netcdf/p05",
            DataSource.SENTINEL2: "https://earthengine.googleapis.com/v1alpha/projects/earthengine-legacy/maps",
            DataSource.ERA5_LAND: "https://cds.climate.copernicus.eu/api/v2"
        }
    
    async def ingest_chirps_rainfall(
        self, 
        start_date: datetime, 
        end_date: datetime
    ) -> List[SatelliteDataPoint]:
        """
        Ingest CHIRPS rainfall data with 5km resolution.
        
        Args:
            start_date: Start date for data retrieval
            end_date: End date for data retrieval
            
        Returns:
            List of satellite data points for rainfall measurements
        """
        logger.info(f"Ingesting CHIRPS rainfall data from {start_date} to {end_date}")
        
        data_points = []
        current_date = start_date
        
        while current_date <= end_date:
            try:
                # Simulate CHIRPS API call (in production, this would be actual API calls)
                rainfall_data = await self._fetch_chirps_data(current_date)
                
                # Process data for each target county
                for county_key, bounds in self.TARGET_COUNTIES.items():
                    county_data = self._filter_geographic_data(
                        rainfall_data, bounds, DataSource.CHIRPS
                    )
                    
                    for point in county_data:
                        data_points.append(SatelliteDataPoint(
                            source=DataSource.CHIRPS,
                            timestamp=current_date,
                            latitude=point['lat'],
                            longitude=point['lon'],
                            value=point['rainfall_mm'],
                            resolution_km=5.0,
                            county=bounds.county_name,
                            quality_flag=point.get('quality', 'good')
                        ))
                
                current_date += timedelta(days=1)
                
            except Exception as e:
                logger.error(f"Error ingesting CHIRPS data for {current_date}: {e}")
                continue
        
        logger.info(f"Successfully ingested {len(data_points)} CHIRPS data points")
        return data_points
    
    async def ingest_sentinel2_ndvi(
        self, 
        start_date: datetime, 
        end_date: datetime
    ) -> List[SatelliteDataPoint]:
        """
        Ingest Sentinel-2 NDVI data with 10m resolution.
        
        Args:
            start_date: Start date for data retrieval
            end_date: End date for data retrieval
            
        Returns:
            List of satellite data points for NDVI measurements
        """
        logger.info(f"Ingesting Sentinel-2 NDVI data from {start_date} to {end_date}")
        
        data_points = []
        
        # Sentinel-2 has 5-day revisit cycle, so we process in 5-day intervals
        current_date = start_date
        
        while current_date <= end_date:
            try:
                # Simulate Sentinel-2 API call via Google Earth Engine
                ndvi_data = await self._fetch_sentinel2_data(current_date)
                
                # Process data for each target county
                for county_key, bounds in self.TARGET_COUNTIES.items():
                    county_data = self._filter_geographic_data(
                        ndvi_data, bounds, DataSource.SENTINEL2
                    )
                    
                    for point in county_data:
                        data_points.append(SatelliteDataPoint(
                            source=DataSource.SENTINEL2,
                            timestamp=current_date,
                            latitude=point['lat'],
                            longitude=point['lon'],
                            value=point['ndvi'],
                            resolution_km=0.01,  # 10m resolution
                            county=bounds.county_name,
                            quality_flag=point.get('quality', 'good')
                        ))
                
                current_date += timedelta(days=5)  # 5-day revisit cycle
                
            except Exception as e:
                logger.error(f"Error ingesting Sentinel-2 data for {current_date}: {e}")
                current_date += timedelta(days=5)
                continue
        
        logger.info(f"Successfully ingested {len(data_points)} Sentinel-2 NDVI data points")
        return data_points
    
    async def ingest_era5_soil_moisture(
        self, 
        start_date: datetime, 
        end_date: datetime
    ) -> List[SatelliteDataPoint]:
        """
        Ingest ERA5-Land soil moisture data with 9km resolution.
        
        Args:
            start_date: Start date for data retrieval
            end_date: End date for data retrieval
            
        Returns:
            List of satellite data points for soil moisture measurements
        """
        logger.info(f"Ingesting ERA5-Land soil moisture data from {start_date} to {end_date}")
        
        data_points = []
        current_date = start_date
        
        while current_date <= end_date:
            try:
                # Simulate ERA5-Land API call
                soil_moisture_data = await self._fetch_era5_data(current_date)
                
                # Process data for each target county
                for county_key, bounds in self.TARGET_COUNTIES.items():
                    county_data = self._filter_geographic_data(
                        soil_moisture_data, bounds, DataSource.ERA5_LAND
                    )
                    
                    for point in county_data:
                        data_points.append(SatelliteDataPoint(
                            source=DataSource.ERA5_LAND,
                            timestamp=current_date,
                            latitude=point['lat'],
                            longitude=point['lon'],
                            value=point['soil_moisture'],
                            resolution_km=9.0,
                            county=bounds.county_name,
                            quality_flag=point.get('quality', 'good')
                        ))
                
                current_date += timedelta(days=1)
                
            except Exception as e:
                logger.error(f"Error ingesting ERA5-Land data for {current_date}: {e}")
                continue
        
        logger.info(f"Successfully ingested {len(data_points)} ERA5-Land soil moisture data points")
        return data_points
    
    async def ingest_all_sources(
        self, 
        start_date: datetime, 
        end_date: datetime
    ) -> Dict[DataSource, List[SatelliteDataPoint]]:
        """
        Ingest data from all satellite sources concurrently.
        
        Args:
            start_date: Start date for data retrieval
            end_date: End date for data retrieval
            
        Returns:
            Dictionary mapping data sources to their respective data points
        """
        logger.info(f"Starting concurrent ingestion from all sources: {start_date} to {end_date}")
        
        # Run all ingestion tasks concurrently
        tasks = [
            self.ingest_chirps_rainfall(start_date, end_date),
            self.ingest_sentinel2_ndvi(start_date, end_date),
            self.ingest_era5_soil_moisture(start_date, end_date)
        ]
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Process results and handle any exceptions
        ingestion_results = {}
        sources = [DataSource.CHIRPS, DataSource.SENTINEL2, DataSource.ERA5_LAND]
        
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                logger.error(f"Error in {sources[i].value} ingestion: {result}")
                ingestion_results[sources[i]] = []
            else:
                ingestion_results[sources[i]] = result
        
        total_points = sum(len(points) for points in ingestion_results.values())
        logger.info(f"Completed ingestion from all sources. Total points: {total_points}")
        
        return ingestion_results
    
    def _filter_geographic_data(
        self, 
        raw_data: List[Dict], 
        bounds: GeographicBounds, 
        source: DataSource
    ) -> List[Dict]:
        """
        Filter satellite data to target geographic bounds.
        
        Args:
            raw_data: Raw satellite data points
            bounds: Geographic boundaries for filtering
            source: Data source type
            
        Returns:
            Filtered data points within the specified bounds
        """
        filtered_data = []
        
        for point in raw_data:
            lat, lon = point['lat'], point['lon']
            
            # Check if point is within county bounds
            if (bounds.min_lat <= lat <= bounds.max_lat and 
                bounds.min_lon <= lon <= bounds.max_lon):
                filtered_data.append(point)
        
        return filtered_data
    
    async def _fetch_chirps_data(self, date: datetime) -> List[Dict]:
        """
        Simulate fetching CHIRPS rainfall data for a specific date.
        
        In production, this would make actual API calls to CHIRPS data service.
        """
        # Simulate realistic rainfall data for Kenya
        np.random.seed(int(date.timestamp()) % 1000)  # Deterministic for testing
        
        data_points = []
        
        # Generate synthetic data points across Kenya region
        for lat in np.arange(-3.0, 0.0, 0.05):  # 5km resolution
            for lon in np.arange(35.0, 38.0, 0.05):
                # Simulate seasonal rainfall patterns
                base_rainfall = 2.0 if date.month in [3, 4, 5, 10, 11, 12] else 0.5
                rainfall = max(0, np.random.normal(base_rainfall, 1.0))
                
                data_points.append({
                    'lat': lat,
                    'lon': lon,
                    'rainfall_mm': rainfall,
                    'quality': 'good' if np.random.random() > 0.1 else 'fair'
                })
        
        return data_points
    
    async def _fetch_sentinel2_data(self, date: datetime) -> List[Dict]:
        """
        Simulate fetching Sentinel-2 NDVI data for a specific date.
        
        In production, this would use Google Earth Engine API.
        """
        # Simulate realistic NDVI data
        np.random.seed(int(date.timestamp()) % 1000)
        
        data_points = []
        
        # Generate synthetic NDVI data at 10m resolution (sampled)
        for lat in np.arange(-3.0, 0.0, 0.01):  # 10m resolution (sampled)
            for lon in np.arange(35.0, 38.0, 0.01):
                # Simulate vegetation health patterns
                base_ndvi = 0.6 if date.month in [3, 4, 5, 10, 11, 12] else 0.3
                ndvi = np.clip(np.random.normal(base_ndvi, 0.2), 0, 1)
                
                data_points.append({
                    'lat': lat,
                    'lon': lon,
                    'ndvi': ndvi,
                    'quality': 'good' if np.random.random() > 0.05 else 'fair'
                })
        
        return data_points
    
    async def _fetch_era5_data(self, date: datetime) -> List[Dict]:
        """
        Simulate fetching ERA5-Land soil moisture data for a specific date.
        
        In production, this would use Copernicus Climate Data Store API.
        """
        # Simulate realistic soil moisture data
        np.random.seed(int(date.timestamp()) % 1000)
        
        data_points = []
        
        # Generate synthetic soil moisture data at 9km resolution
        for lat in np.arange(-3.0, 0.0, 0.09):  # 9km resolution
            for lon in np.arange(35.0, 38.0, 0.09):
                # Simulate soil moisture patterns (0-1 scale)
                base_moisture = 0.4 if date.month in [3, 4, 5, 10, 11, 12] else 0.2
                soil_moisture = np.clip(np.random.normal(base_moisture, 0.15), 0, 1)
                
                data_points.append({
                    'lat': lat,
                    'lon': lon,
                    'soil_moisture': soil_moisture,
                    'quality': 'good' if np.random.random() > 0.08 else 'fair'
                })
        
        return data_points
    
    async def ingest_all_sources_with_validation(
        self, 
        start_date: datetime, 
        end_date: datetime,
        validation_service
    ) -> Dict[DataSource, Tuple[List[SatelliteDataPoint], Any]]:
        """
        Ingest data from all satellite sources with validation and quality checks.
        
        Args:
            start_date: Start date for data retrieval
            end_date: End date for data retrieval
            validation_service: Data validation service instance
            
        Returns:
            Dictionary mapping data sources to tuples of (data_points, validation_result)
        """
        logger.info(f"Starting validated ingestion from all sources: {start_date} to {end_date}")
        
        # Run all ingestion tasks concurrently with retry logic
        async def ingest_with_retry(source: DataSource, method):
            return await validation_service.retry_with_backoff(method, start_date, end_date)
        
        tasks = [
            ingest_with_retry(DataSource.CHIRPS, self.ingest_chirps_rainfall),
            ingest_with_retry(DataSource.SENTINEL2, self.ingest_sentinel2_ndvi),
            ingest_with_retry(DataSource.ERA5_LAND, self.ingest_era5_soil_moisture)
        ]
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Process results and validate data
        validated_results = {}
        sources = [DataSource.CHIRPS, DataSource.SENTINEL2, DataSource.ERA5_LAND]
        
        for i, result in enumerate(results):
            source = sources[i]
            
            if isinstance(result, Exception):
                logger.error(f"Error in {source.value} ingestion: {result}")
                validated_results[source] = ([], None)
                continue
            
            data_points = result
            
            # Validate data freshness
            freshness_validation = await validation_service.validate_data_freshness(
                data_points, source
            )
            
            # Validate data quality
            quality_validation = await validation_service.validate_data_quality(data_points)
            
            # Fill gaps if needed
            filled_points, gap_validation = await validation_service.fill_data_gaps(data_points)
            
            # Combine validation results
            combined_validation = {
                'freshness': freshness_validation,
                'quality': quality_validation,
                'gap_filling': gap_validation,
                'overall_valid': (freshness_validation.is_valid and 
                                quality_validation.is_valid),
                'total_points': len(filled_points),
                'original_points': len(data_points),
                'gaps_filled': gap_validation.gap_filled
            }
            
            validated_results[source] = (filled_points, combined_validation)
        
        total_points = sum(len(points) for points, _ in validated_results.values())
        logger.info(f"Completed validated ingestion from all sources. Total points: {total_points}")
        
        return validated_results


    async def close(self):
        """Close the HTTP client."""
        await self.client.aclose()


# Factory function for creating the service
def create_satellite_data_service() -> SatelliteDataIngestionService:
    """Create and return a satellite data ingestion service instance."""
    return SatelliteDataIngestionService()