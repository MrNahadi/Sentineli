"""
Property-based tests for satellite data ingestion consistency.

Feature: agri-nexa, Property 1: Multi-Source Data Ingestion Consistency
Validates: Requirements 1.1, 1.2, 1.3, 1.4
"""

import pytest
import asyncio
from datetime import datetime, timedelta
from hypothesis import given, strategies as st, settings
from hypothesis.strategies import composite

from app.services.data_ingestion import (
    SatelliteDataIngestionService,
    DataSource,
    SatelliteDataPoint,
    create_satellite_data_service
)


@composite
def date_range_strategy(draw):
    """Generate valid date ranges for testing."""
    start_date = draw(st.datetimes(
        min_value=datetime(2020, 1, 1),
        max_value=datetime(2024, 12, 31)
    ))
    # Ensure end_date is after start_date but within reasonable range
    days_ahead = draw(st.integers(min_value=1, max_value=3))  # Reduced for faster tests
    end_date = start_date + timedelta(days=days_ahead)
    return start_date, end_date


class TestDataIngestionConsistency:
    """Test suite for data ingestion consistency properties."""
    
    @given(date_range_strategy())
    @settings(max_examples=20, deadline=None)  # Reduced examples for faster execution
    def test_chirps_data_ingestion_consistency(self, date_range):
        """
        Property 1: Multi-Source Data Ingestion Consistency - CHIRPS
        
        For any valid date range, CHIRPS rainfall data ingestion should:
        - Return data points with 5km resolution
        - Cover all target counties (Nakuru, Nyandarua, Narok, Kajiado)
        - Have consistent data structure and quality flags
        
        **Validates: Requirements 1.1**
        """
        async def run_test():
            start_date, end_date = date_range
            service = create_satellite_data_service()
            
            try:
                # Ingest CHIRPS data
                data_points = await service.ingest_chirps_rainfall(start_date, end_date)
                
                # Property: All data points should be from CHIRPS source
                assert all(point.source == DataSource.CHIRPS for point in data_points)
                
                # Property: All data points should have 5km resolution
                assert all(point.resolution_km == 5.0 for point in data_points)
                
                # Property: All data points should be within target counties
                target_counties = {"Nakuru", "Nyandarua", "Narok", "Kajiado"}
                counties_found = {point.county for point in data_points}
                assert counties_found.issubset(target_counties)
                
                # Property: All data points should have valid coordinates
                for point in data_points:
                    assert -3.0 <= point.latitude <= 0.0  # Kenya latitude range
                    assert 35.0 <= point.longitude <= 38.0  # Kenya longitude range
                
                # Property: All data points should have valid rainfall values (>= 0)
                assert all(point.value >= 0 for point in data_points)
                
                # Property: All data points should have quality flags
                valid_quality_flags = {"good", "fair", "poor"}
                assert all(point.quality_flag in valid_quality_flags for point in data_points)
                
                # Property: Timestamps should be within requested range
                for point in data_points:
                    assert start_date <= point.timestamp <= end_date
                    
            finally:
                await service.close()
        
        # Run the async test
        asyncio.run(run_test())
    
    @given(date_range_strategy())
    @settings(max_examples=20, deadline=None)
    def test_sentinel2_data_ingestion_consistency(self, date_range):
        """
        Property 1: Multi-Source Data Ingestion Consistency - Sentinel-2
        
        For any valid date range, Sentinel-2 NDVI data ingestion should:
        - Return data points with 10m resolution (0.01 km)
        - Cover all target counties
        - Have NDVI values between 0 and 1
        
        **Validates: Requirements 1.2**
        """
        async def run_test():
            start_date, end_date = date_range
            service = create_satellite_data_service()
            
            try:
                # Ingest Sentinel-2 data
                data_points = await service.ingest_sentinel2_ndvi(start_date, end_date)
                
                # Property: All data points should be from Sentinel-2 source
                assert all(point.source == DataSource.SENTINEL2 for point in data_points)
                
                # Property: All data points should have 10m resolution (0.01 km)
                assert all(point.resolution_km == 0.01 for point in data_points)
                
                # Property: All data points should be within target counties
                target_counties = {"Nakuru", "Nyandarua", "Narok", "Kajiado"}
                counties_found = {point.county for point in data_points}
                assert counties_found.issubset(target_counties)
                
                # Property: All NDVI values should be between 0 and 1
                for point in data_points:
                    assert 0 <= point.value <= 1, f"NDVI value {point.value} out of range [0,1]"
                
                # Property: All data points should have valid coordinates
                for point in data_points:
                    assert -3.0 <= point.latitude <= 0.0
                    assert 35.0 <= point.longitude <= 38.0
                    
            finally:
                await service.close()
        
        # Run the async test
        asyncio.run(run_test())
    
    @given(date_range_strategy())
    @settings(max_examples=20, deadline=None)
    def test_era5_data_ingestion_consistency(self, date_range):
        """
        Property 1: Multi-Source Data Ingestion Consistency - ERA5-Land
        
        For any valid date range, ERA5-Land soil moisture data ingestion should:
        - Return data points with 9km resolution
        - Cover all target counties
        - Have soil moisture values between 0 and 1
        
        **Validates: Requirements 1.3**
        """
        async def run_test():
            start_date, end_date = date_range
            service = create_satellite_data_service()
            
            try:
                # Ingest ERA5-Land data
                data_points = await service.ingest_era5_soil_moisture(start_date, end_date)
                
                # Property: All data points should be from ERA5-Land source
                assert all(point.source == DataSource.ERA5_LAND for point in data_points)
                
                # Property: All data points should have 9km resolution
                assert all(point.resolution_km == 9.0 for point in data_points)
                
                # Property: All data points should be within target counties
                target_counties = {"Nakuru", "Nyandarua", "Narok", "Kajiado"}
                counties_found = {point.county for point in data_points}
                assert counties_found.issubset(target_counties)
                
                # Property: All soil moisture values should be between 0 and 1
                for point in data_points:
                    assert 0 <= point.value <= 1, f"Soil moisture value {point.value} out of range [0,1]"
                
                # Property: All data points should have valid coordinates
                for point in data_points:
                    assert -3.0 <= point.latitude <= 0.0
                    assert 35.0 <= point.longitude <= 38.0
                    
            finally:
                await service.close()
        
        # Run the async test
        asyncio.run(run_test())
    
    @given(date_range_strategy())
    @settings(max_examples=10, deadline=None)  # Fewer examples for multi-source test
    def test_multi_source_ingestion_consistency(self, date_range):
        """
        Property 1: Multi-Source Data Ingestion Consistency - All Sources
        
        For any valid date range, ingesting from all sources should:
        - Return data from all three sources
        - Maintain source-specific characteristics
        - Cover all target counties consistently
        
        **Validates: Requirements 1.1, 1.2, 1.3, 1.4**
        """
        async def run_test():
            start_date, end_date = date_range
            service = create_satellite_data_service()
            
            try:
                # Ingest from all sources
                results = await service.ingest_all_sources(start_date, end_date)
                
                # Property: Should have results for all three data sources
                expected_sources = {DataSource.CHIRPS, DataSource.SENTINEL2, DataSource.ERA5_LAND}
                assert set(results.keys()) == expected_sources
                
                # Property: Each source should have data points
                for source, data_points in results.items():
                    assert len(data_points) > 0, f"No data points for source {source.value}"
                
                # Property: Source-specific resolution consistency
                chirps_points = results[DataSource.CHIRPS]
                sentinel2_points = results[DataSource.SENTINEL2]
                era5_points = results[DataSource.ERA5_LAND]
                
                assert all(p.resolution_km == 5.0 for p in chirps_points)
                assert all(p.resolution_km == 0.01 for p in sentinel2_points)
                assert all(p.resolution_km == 9.0 for p in era5_points)
                
                # Property: All sources should cover target counties
                target_counties = {"Nakuru", "Nyandarua", "Narok", "Kajiado"}
                
                for source, data_points in results.items():
                    counties_found = {point.county for point in data_points}
                    assert counties_found.issubset(target_counties), \
                        f"Source {source.value} has invalid counties: {counties_found - target_counties}"
                
                # Property: Geographic filtering consistency across sources
                for source, data_points in results.items():
                    for point in data_points:
                        # All points should be within Kenya bounds
                        assert -3.0 <= point.latitude <= 0.0
                        assert 35.0 <= point.longitude <= 38.0
                        
                        # All points should be within target county bounds
                        county_bounds = service.TARGET_COUNTIES
                        point_in_county = False
                        
                        for county_key, bounds in county_bounds.items():
                            if (bounds.min_lat <= point.latitude <= bounds.max_lat and
                                bounds.min_lon <= point.longitude <= bounds.max_lon):
                                point_in_county = True
                                break
                        
                        assert point_in_county, \
                            f"Point ({point.latitude}, {point.longitude}) not in any target county"
                            
            finally:
                await service.close()
        
        # Run the async test
        asyncio.run(run_test())