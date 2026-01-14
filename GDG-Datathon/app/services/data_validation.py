"""
Data validation and quality checks for satellite data ingestion.

This module implements:
- Data freshness validation (6-hour update requirement)
- Error handling with exponential backoff retry
- Data quality flags and gap filling logic
"""

import asyncio
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
from enum import Enum
import math

import httpx
import numpy as np

from app.services.data_ingestion import SatelliteDataPoint, DataSource

logger = logging.getLogger(__name__)


class DataQuality(Enum):
    """Data quality levels."""
    EXCELLENT = "excellent"
    GOOD = "good"
    FAIR = "fair"
    POOR = "poor"
    INVALID = "invalid"


class ValidationError(Exception):
    """Custom exception for data validation errors."""
    pass


@dataclass
class ValidationResult:
    """Result of data validation."""
    is_valid: bool
    quality_score: float  # 0.0 to 1.0
    quality_level: DataQuality
    issues: List[str]
    freshness_hours: Optional[float] = None
    gap_filled: bool = False


@dataclass
class RetryConfig:
    """Configuration for exponential backoff retry."""
    max_retries: int = 3
    base_delay: float = 1.0
    max_delay: float = 60.0
    exponential_base: float = 2.0


class DataValidationService:
    """Service for validating satellite data quality and freshness."""
    
    # Data freshness requirements (in hours)
    FRESHNESS_REQUIREMENTS = {
        DataSource.CHIRPS: 6.0,      # 6-hour requirement
        DataSource.SENTINEL2: 120.0,  # 5-day revisit cycle
        DataSource.ERA5_LAND: 6.0     # 6-hour requirement
    }
    
    # Quality thresholds
    QUALITY_THRESHOLDS = {
        DataQuality.EXCELLENT: 0.95,
        DataQuality.GOOD: 0.80,
        DataQuality.FAIR: 0.60,
        DataQuality.POOR: 0.30,
        DataQuality.INVALID: 0.0
    }
    
    def __init__(self):
        """Initialize the data validation service."""
        self.retry_config = RetryConfig()
    
    async def validate_data_freshness(
        self, 
        data_points: List[SatelliteDataPoint],
        source: DataSource,
        current_time: Optional[datetime] = None
    ) -> ValidationResult:
        """
        Validate data freshness according to 6-hour update requirement.
        
        Args:
            data_points: List of satellite data points to validate
            source: Data source type
            current_time: Current time for comparison (defaults to now)
            
        Returns:
            ValidationResult with freshness validation details
        """
        if current_time is None:
            current_time = datetime.now(datetime.timezone.utc)
        
        if not data_points:
            return ValidationResult(
                is_valid=False,
                quality_score=0.0,
                quality_level=DataQuality.INVALID,
                issues=["No data points provided"],
                freshness_hours=None
            )
        
        # Find the most recent data point
        latest_timestamp = max(point.timestamp for point in data_points)
        freshness_hours = (current_time - latest_timestamp).total_seconds() / 3600
        
        # Check against freshness requirement
        required_freshness = self.FRESHNESS_REQUIREMENTS[source]
        is_fresh = freshness_hours <= required_freshness
        
        # Calculate quality score based on freshness
        if is_fresh:
            # Linear decay from 1.0 to 0.8 over the allowed freshness period
            quality_score = max(0.8, 1.0 - (freshness_hours / required_freshness) * 0.2)
        else:
            # Exponential decay after freshness threshold
            excess_hours = freshness_hours - required_freshness
            quality_score = 0.8 * math.exp(-excess_hours / required_freshness)
        
        quality_level = self._determine_quality_level(quality_score)
        
        issues = []
        if not is_fresh:
            issues.append(f"Data is {freshness_hours:.1f} hours old, exceeds {required_freshness} hour requirement")
        
        return ValidationResult(
            is_valid=is_fresh,
            quality_score=quality_score,
            quality_level=quality_level,
            issues=issues,
            freshness_hours=freshness_hours
        )
    
    async def validate_data_quality(
        self, 
        data_points: List[SatelliteDataPoint]
    ) -> ValidationResult:
        """
        Validate data quality based on various quality indicators.
        
        Args:
            data_points: List of satellite data points to validate
            
        Returns:
            ValidationResult with quality validation details
        """
        if not data_points:
            return ValidationResult(
                is_valid=False,
                quality_score=0.0,
                quality_level=DataQuality.INVALID,
                issues=["No data points provided"]
            )
        
        issues = []
        quality_scores = []
        
        # Check for valid coordinates
        valid_coords = 0
        for point in data_points:
            if self._is_valid_coordinate(point.latitude, point.longitude):
                valid_coords += 1
            else:
                issues.append(f"Invalid coordinates: ({point.latitude}, {point.longitude})")
        
        coord_score = valid_coords / len(data_points)
        quality_scores.append(coord_score)
        
        # Check for valid data values
        valid_values = 0
        for point in data_points:
            if self._is_valid_data_value(point.value, point.source):
                valid_values += 1
            else:
                issues.append(f"Invalid {point.source.value} value: {point.value}")
        
        value_score = valid_values / len(data_points)
        quality_scores.append(value_score)
        
        # Check quality flags distribution
        quality_flag_counts = {}
        for point in data_points:
            quality_flag_counts[point.quality_flag] = quality_flag_counts.get(point.quality_flag, 0) + 1
        
        # Calculate quality flag score (higher is better)
        good_quality_count = quality_flag_counts.get("good", 0) + quality_flag_counts.get("excellent", 0)
        flag_score = good_quality_count / len(data_points)
        quality_scores.append(flag_score)
        
        # Check for temporal consistency
        temporal_score = self._check_temporal_consistency(data_points)
        quality_scores.append(temporal_score)
        
        if temporal_score < 0.8:
            issues.append("Temporal inconsistencies detected in data")
        
        # Calculate overall quality score (weighted average)
        weights = [0.3, 0.4, 0.2, 0.1]  # coordinates, values, flags, temporal
        overall_score = sum(score * weight for score, weight in zip(quality_scores, weights))
        
        quality_level = self._determine_quality_level(overall_score)
        # Invalid coordinates should make the data invalid regardless of other factors
        is_valid = overall_score >= self.QUALITY_THRESHOLDS[DataQuality.FAIR] and coord_score > 0.5
        
        return ValidationResult(
            is_valid=is_valid,
            quality_score=overall_score,
            quality_level=quality_level,
            issues=issues
        )
    
    async def fill_data_gaps(
        self, 
        data_points: List[SatelliteDataPoint],
        max_gap_hours: int = 24
    ) -> Tuple[List[SatelliteDataPoint], ValidationResult]:
        """
        Fill gaps in satellite data using interpolation.
        
        Args:
            data_points: List of satellite data points with potential gaps
            max_gap_hours: Maximum gap size to fill (in hours)
            
        Returns:
            Tuple of (filled_data_points, validation_result)
        """
        if len(data_points) < 2:
            return data_points, ValidationResult(
                is_valid=True,
                quality_score=1.0,
                quality_level=DataQuality.GOOD,
                issues=[],
                gap_filled=False
            )
        
        # Sort data points by timestamp
        sorted_points = sorted(data_points, key=lambda p: p.timestamp)
        filled_points = []
        gaps_filled = 0
        issues = []
        
        for i in range(len(sorted_points)):
            filled_points.append(sorted_points[i])
            
            # Check for gaps to the next point
            if i < len(sorted_points) - 1:
                current_time = sorted_points[i].timestamp
                next_time = sorted_points[i + 1].timestamp
                gap_hours = (next_time - current_time).total_seconds() / 3600
                
                # Fill gap if it's within acceptable range
                if gap_hours > 1 and gap_hours <= max_gap_hours:
                    interpolated_points = self._interpolate_gap(
                        sorted_points[i], 
                        sorted_points[i + 1], 
                        gap_hours
                    )
                    filled_points.extend(interpolated_points)
                    gaps_filled += len(interpolated_points)
                elif gap_hours > max_gap_hours:
                    issues.append(f"Gap of {gap_hours:.1f} hours too large to fill")
        
        # Calculate quality score based on gap filling
        original_count = len(data_points)
        filled_count = gaps_filled
        gap_fill_ratio = filled_count / (original_count + filled_count) if filled_count > 0 else 0
        
        # Quality decreases with more gap filling
        quality_score = max(0.6, 1.0 - gap_fill_ratio * 0.4)
        quality_level = self._determine_quality_level(quality_score)
        
        validation_result = ValidationResult(
            is_valid=True,
            quality_score=quality_score,
            quality_level=quality_level,
            issues=issues,
            gap_filled=gaps_filled > 0
        )
        
        logger.info(f"Filled {gaps_filled} data gaps from {original_count} original points")
        
        return filled_points, validation_result
    
    async def retry_with_backoff(
        self, 
        operation: callable, 
        *args, 
        **kwargs
    ) -> Any:
        """
        Execute operation with exponential backoff retry logic.
        
        Args:
            operation: Async function to execute
            *args: Arguments for the operation
            **kwargs: Keyword arguments for the operation
            
        Returns:
            Result of the operation
            
        Raises:
            Exception: If all retries are exhausted
        """
        last_exception = None
        
        for attempt in range(self.retry_config.max_retries + 1):
            try:
                return await operation(*args, **kwargs)
            except Exception as e:
                last_exception = e
                
                if attempt == self.retry_config.max_retries:
                    logger.error(f"Operation failed after {self.retry_config.max_retries} retries: {e}")
                    raise e
                
                # Calculate delay with exponential backoff
                delay = min(
                    self.retry_config.base_delay * (self.retry_config.exponential_base ** attempt),
                    self.retry_config.max_delay
                )
                
                logger.warning(f"Operation failed (attempt {attempt + 1}), retrying in {delay:.1f}s: {e}")
                await asyncio.sleep(delay)
        
        # This should never be reached, but just in case
        raise last_exception
    
    def _is_valid_coordinate(self, latitude: float, longitude: float) -> bool:
        """Check if coordinates are valid for Kenya region."""
        # Kenya bounds: approximately -4.7 to 5.0 latitude, 33.9 to 41.9 longitude
        # Target counties are more restrictive: -3.0 to 0.0 latitude, 35.0 to 38.0 longitude
        return (-5.0 <= latitude <= 6.0 and 33.0 <= longitude <= 42.0)
    
    def _is_valid_data_value(self, value: float, source: DataSource) -> bool:
        """Check if data value is valid for the given source."""
        if math.isnan(value) or math.isinf(value):
            return False
        
        if source == DataSource.CHIRPS:
            # Rainfall: 0 to 500mm per day (extreme upper bound)
            return 0 <= value <= 500
        elif source == DataSource.SENTINEL2:
            # NDVI: -1 to 1, but typically 0 to 1 for vegetation
            return -1 <= value <= 1
        elif source == DataSource.ERA5_LAND:
            # Soil moisture: 0 to 1 (volumetric water content)
            return 0 <= value <= 1
        
        return True
    
    def _check_temporal_consistency(self, data_points: List[SatelliteDataPoint]) -> float:
        """Check temporal consistency of data points."""
        if len(data_points) < 2:
            return 1.0
        
        # Sort by timestamp
        sorted_points = sorted(data_points, key=lambda p: p.timestamp)
        
        # Check for reasonable temporal spacing
        consistent_intervals = 0
        total_intervals = len(sorted_points) - 1
        
        for i in range(total_intervals):
            interval_hours = (sorted_points[i + 1].timestamp - sorted_points[i].timestamp).total_seconds() / 3600
            
            # Consider intervals between 1 hour and 7 days as reasonable
            if 1 <= interval_hours <= 168:  # 1 hour to 7 days
                consistent_intervals += 1
        
        return consistent_intervals / total_intervals if total_intervals > 0 else 1.0
    
    def _interpolate_gap(
        self, 
        point1: SatelliteDataPoint, 
        point2: SatelliteDataPoint, 
        gap_hours: float
    ) -> List[SatelliteDataPoint]:
        """Interpolate data points to fill a temporal gap."""
        # Simple linear interpolation for demonstration
        # In production, this could use more sophisticated methods
        
        interpolated_points = []
        
        # Create one interpolated point in the middle of the gap
        if gap_hours >= 2:  # Only interpolate if gap is at least 2 hours
            mid_time = point1.timestamp + timedelta(hours=gap_hours / 2)
            mid_value = (point1.value + point2.value) / 2
            mid_lat = (point1.latitude + point2.latitude) / 2
            mid_lon = (point1.longitude + point2.longitude) / 2
            
            interpolated_point = SatelliteDataPoint(
                source=point1.source,
                timestamp=mid_time,
                latitude=mid_lat,
                longitude=mid_lon,
                value=mid_value,
                resolution_km=point1.resolution_km,
                county=point1.county,
                quality_flag="interpolated"
            )
            
            interpolated_points.append(interpolated_point)
        
        return interpolated_points
    
    def _determine_quality_level(self, quality_score: float) -> DataQuality:
        """Determine quality level based on quality score."""
        for level, threshold in self.QUALITY_THRESHOLDS.items():
            if quality_score >= threshold:
                return level
        return DataQuality.INVALID


# Factory function for creating the service
def create_data_validation_service() -> DataValidationService:
    """Create and return a data validation service instance."""
    return DataValidationService()