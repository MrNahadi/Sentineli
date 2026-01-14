"""
Property-based tests for data processing reliability.

Feature: agri-nexa, Property 21: External API Integration Reliability
Validates: Requirements 1.6, 12.3, 12.4, 12.5, 12.6
"""

import pytest
import asyncio
from datetime import datetime, timedelta
from hypothesis import given, strategies as st, settings
from hypothesis.strategies import composite
from unittest.mock import AsyncMock, patch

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


@composite
def failure_scenario_strategy(draw):
    """Generate failure scenarios for testing reliability."""
    failure_type = draw(st.sampled_from([
        "network_timeout",
        "api_error",
        "invalid_response",
        "partial_failure"
    ]))
    
    retry_count = draw(st.integers(min_value=1, max_value=5))
    
    return failure_type, retry_count


@composite
def api_response_strategy(draw):
    """Generate various API response scenarios."""
    response_type = draw(st.sampled_from([
        "success",
        "empty_response",
        "malformed_data",
        "timeout",
        "server_error"
    ]))
    
    return response_type


class TestDataProcessingReliability:
    """Test suite for data processing reliability properties."""
    
    @given(failure_scenario_strategy())
    @settings(max_examples=5, deadline=None)
    def test_exponential_backoff_retry_reliability(self, failure_scenario):
        """
        Property 21: External API Integration Reliability - Retry Logic
        
        For any failure scenario, the retry mechanism should:
        - Implement exponential backoff with proper delays
        - Respect maximum retry limits
        - Handle different types of failures gracefully
        - Log failures appropriately
        
        **Validates: Requirements 1.6, 12.3, 12.4**
        """
        async def run_test():
            failure_type, retry_count = failure_scenario
            validation_service = create_data_validation_service()
            
            # Mock operation that fails
            call_count = 0
            async def failing_operation():
                nonlocal call_count
                call_count += 1
                
                if failure_type == "network_timeout":
                    raise asyncio.TimeoutError("Network timeout")
                elif failure_type == "api_error":
                    raise Exception("API returned error 500")
                elif failure_type == "invalid_response":
                    raise ValueError("Invalid response format")
                elif failure_type == "partial_failure":
                    if call_count <= retry_count:
                        raise Exception("Temporary failure")
                    return "success"
                
                raise Exception("Unknown failure")
            
            # Test retry logic
            try:
                result = await validation_service.retry_with_backoff(failing_operation)
                
                # Property: If operation eventually succeeds, result should be returned
                if failure_type == "partial_failure":
                    assert result == "success"
                    assert call_count == retry_count + 1
                
            except Exception as e:
                # Property: Should exhaust all retries before giving up
                expected_calls = validation_service.retry_config.max_retries + 1
                assert call_count == expected_calls
                
                # Property: Should preserve original exception type for known failures
                if failure_type == "network_timeout":
                    assert isinstance(e, asyncio.TimeoutError)
                elif failure_type == "invalid_response":
                    assert isinstance(e, ValueError)
        
        # Run the async test
        asyncio.run(run_test())
    
    @given(api_response_strategy())
    @settings(max_examples=5, deadline=None)
    def test_api_integration_error_handling(self, api_response_type):
        """
        Property 21: External API Integration Reliability - Error Handling
        
        For any API response scenario, the system should:
        - Handle various response types gracefully
        - Maintain system stability during failures
        - Provide meaningful error information
        - Continue processing other sources when one fails
        
        **Validates: Requirements 12.5, 12.6**
        """
        async def run_test():
            service = create_satellite_data_service()
            
            # Mock different API response scenarios
            original_fetch_chirps = service._fetch_chirps_data
            
            async def mock_fetch_chirps(date):
                if api_response_type == "success":
                    return await original_fetch_chirps(date)
                elif api_response_type == "empty_response":
                    return []
                elif api_response_type == "malformed_data":
                    return [{"invalid": "data", "missing": "required_fields"}]
                elif api_response_type == "timeout":
                    raise asyncio.TimeoutError("API timeout")
                elif api_response_type == "server_error":
                    raise Exception("Server returned 500 error")
                
                return []
            
            service._fetch_chirps_data = mock_fetch_chirps
            
            try:
                start_date = datetime(2024, 6, 1)
                end_date = datetime(2024, 6, 2)
                
                # Test individual source reliability
                if api_response_type in ["success", "empty_response"]:
                    # Should handle gracefully
                    data_points = await service.ingest_chirps_rainfall(start_date, end_date)
                    
                    # Property: Should return list even if empty
                    assert isinstance(data_points, list)
                    
                    if api_response_type == "empty_response":
                        # Property: Empty response should result in empty list
                        assert len(data_points) == 0
                    
                elif api_response_type in ["timeout", "server_error"]:
                    # Should raise exception but not crash system
                    try:
                        data_points = await service.ingest_chirps_rainfall(start_date, end_date)
                        # If no exception, should still return valid list
                        assert isinstance(data_points, list)
                    except Exception as e:
                        # Property: Should raise meaningful exception
                        assert str(e) is not None and len(str(e)) > 0
                
                # Test multi-source reliability
                results = await service.ingest_all_sources(start_date, end_date)
                
                # Property: Should have results for all sources (even if some failed)
                expected_sources = {DataSource.CHIRPS, DataSource.SENTINEL2, DataSource.ERA5_LAND}
                assert set(results.keys()) == expected_sources
                
                # Property: Failed sources should have empty lists, not None
                for source, data_points in results.items():
                    assert isinstance(data_points, list)
                    
            finally:
                await service.close()
        
        # Run the async test
        asyncio.run(run_test())
    
    @given(st.integers(min_value=1, max_value=10))
    @settings(max_examples=5, deadline=None)
    def test_data_validation_reliability(self, data_point_count):
        """
        Property 21: Data Validation Reliability
        
        For any number of data points, validation should:
        - Handle edge cases (empty, single point, many points)
        - Provide consistent quality scoring
        - Never crash on invalid input
        - Return meaningful validation results
        
        **Validates: Requirements 1.6**
        """
        async def run_test():
            validation_service = create_data_validation_service()
            
            # Generate test data points with various quality levels
            data_points = []
            base_time = datetime(2024, 6, 15)
            
            for i in range(data_point_count):
                # Create data points with varying quality
                quality_flag = "good" if i % 3 == 0 else ("fair" if i % 3 == 1 else "poor")
                
                point = SatelliteDataPoint(
                    source=DataSource.CHIRPS,
                    timestamp=base_time + timedelta(hours=i),
                    latitude=-1.0 + (i * 0.1) % 2.0,  # Valid Kenya coordinates
                    longitude=36.0 + (i * 0.1) % 2.0,
                    value=max(0, 5.0 + (i * 0.5) % 10.0),  # Valid rainfall values
                    resolution_km=5.0,
                    county="Nakuru",
                    quality_flag=quality_flag
                )
                data_points.append(point)
            
            # Test freshness validation
            freshness_result = await validation_service.validate_data_freshness(
                data_points, DataSource.CHIRPS
            )
            
            # Property: Validation should always return ValidationResult
            assert isinstance(freshness_result, ValidationResult)
            assert isinstance(freshness_result.is_valid, bool)
            assert 0.0 <= freshness_result.quality_score <= 1.0
            assert isinstance(freshness_result.quality_level, DataQuality)
            assert isinstance(freshness_result.issues, list)
            
            # Test quality validation
            quality_result = await validation_service.validate_data_quality(data_points)
            
            # Property: Quality validation should be consistent
            assert isinstance(quality_result, ValidationResult)
            assert isinstance(quality_result.is_valid, bool)
            assert 0.0 <= quality_result.quality_score <= 1.0
            
            # Property: More data points should not decrease reliability
            if data_point_count > 1:
                # Quality score should be reasonable for valid data
                assert quality_result.quality_score > 0.0
            
            # Test gap filling
            filled_points, gap_result = await validation_service.fill_data_gaps(data_points)
            
            # Property: Gap filling should never reduce data count
            assert len(filled_points) >= len(data_points)
            
            # Property: Gap filling result should be valid
            assert isinstance(gap_result, ValidationResult)
            assert isinstance(gap_result.gap_filled, bool)
        
        # Run the async test
        asyncio.run(run_test())
    
    @given(st.integers(min_value=0, max_value=3))
    @settings(max_examples=4, deadline=None)
    def test_concurrent_source_processing_reliability(self, failing_sources_count):
        """
        Property 21: Concurrent Processing Reliability
        
        For any number of failing sources (0-3), the system should:
        - Continue processing successful sources
        - Handle concurrent failures gracefully
        - Maintain data integrity across sources
        - Provide partial results when possible
        
        **Validates: Requirements 12.3, 12.4, 12.5**
        """
        async def run_test():
            service = create_satellite_data_service()
            validation_service = create_data_validation_service()
            
            # Mock failures for specified number of sources
            sources = [DataSource.CHIRPS, DataSource.SENTINEL2, DataSource.ERA5_LAND]
            failing_sources = sources[:failing_sources_count]
            
            original_methods = {}
            
            # Store original methods
            original_methods[DataSource.CHIRPS] = service.ingest_chirps_rainfall
            original_methods[DataSource.SENTINEL2] = service.ingest_sentinel2_ndvi
            original_methods[DataSource.ERA5_LAND] = service.ingest_era5_soil_moisture
            
            # Mock failing sources
            async def failing_method(*args, **kwargs):
                raise Exception("Simulated source failure")
            
            if DataSource.CHIRPS in failing_sources:
                service.ingest_chirps_rainfall = failing_method
            if DataSource.SENTINEL2 in failing_sources:
                service.ingest_sentinel2_ndvi = failing_method
            if DataSource.ERA5_LAND in failing_sources:
                service.ingest_era5_soil_moisture = failing_method
            
            try:
                start_date = datetime(2024, 6, 1)
                end_date = datetime(2024, 6, 2)
                
                # Test concurrent processing with failures
                results = await service.ingest_all_sources(start_date, end_date)
                
                # Property: Should have results for all sources (even failed ones)
                expected_sources = {DataSource.CHIRPS, DataSource.SENTINEL2, DataSource.ERA5_LAND}
                assert set(results.keys()) == expected_sources
                
                # Property: Failed sources should have empty results
                successful_sources = 3 - failing_sources_count
                empty_results = 0
                non_empty_results = 0
                
                for source, data_points in results.items():
                    assert isinstance(data_points, list)
                    if len(data_points) == 0:
                        empty_results += 1
                    else:
                        non_empty_results += 1
                
                # Property: Number of empty results should match failing sources
                assert empty_results == failing_sources_count
                
                # Property: Should have successful results if any sources work
                if successful_sources > 0:
                    assert non_empty_results > 0
                
                # Test validated ingestion with failures
                if hasattr(service, 'ingest_all_sources_with_validation'):
                    validated_results = await service.ingest_all_sources_with_validation(
                        start_date, end_date, validation_service
                    )
                    
                    # Property: Validated results should handle failures gracefully
                    assert isinstance(validated_results, dict)
                    assert len(validated_results) == 3  # All sources should be present
                    
            finally:
                # Restore original methods
                service.ingest_chirps_rainfall = original_methods[DataSource.CHIRPS]
                service.ingest_sentinel2_ndvi = original_methods[DataSource.SENTINEL2]
                service.ingest_era5_soil_moisture = original_methods[DataSource.ERA5_LAND]
                await service.close()
        
        # Run the async test
        asyncio.run(run_test())
    
    def test_edge_case_handling_reliability(self):
        """
        Property 21: Edge Case Handling Reliability
        
        The system should handle various edge cases reliably:
        - Empty data sets
        - Invalid timestamps
        - Extreme coordinate values
        - Malformed data structures
        
        **Validates: Requirements 1.6, 12.6**
        """
        async def run_test():
            validation_service = create_data_validation_service()
            
            # Test empty data validation
            empty_result = await validation_service.validate_data_quality([])
            
            # Property: Empty data should be handled gracefully
            assert isinstance(empty_result, ValidationResult)
            assert not empty_result.is_valid
            assert empty_result.quality_score == 0.0
            assert "No data points provided" in empty_result.issues
            
            # Test single data point
            single_point = SatelliteDataPoint(
                source=DataSource.CHIRPS,
                timestamp=datetime(2024, 6, 15),
                latitude=-1.0,
                longitude=36.0,
                value=5.0,
                resolution_km=5.0,
                county="Nakuru",
                quality_flag="good"
            )
            
            single_result = await validation_service.validate_data_quality([single_point])
            
            # Property: Single valid point should pass validation
            assert isinstance(single_result, ValidationResult)
            assert single_result.is_valid
            assert single_result.quality_score > 0.0
            
            # Test invalid coordinates
            invalid_point = SatelliteDataPoint(
                source=DataSource.CHIRPS,
                timestamp=datetime(2024, 6, 15),
                latitude=999.0,  # Invalid latitude
                longitude=999.0,  # Invalid longitude
                value=5.0,
                resolution_km=5.0,
                county="Nakuru",
                quality_flag="good"
            )
            
            invalid_result = await validation_service.validate_data_quality([invalid_point])
            
            # Property: Invalid coordinates should be detected
            assert isinstance(invalid_result, ValidationResult)
            assert not invalid_result.is_valid
            assert any("Invalid coordinates" in issue for issue in invalid_result.issues)
        
        # Run the async test
        asyncio.run(run_test())