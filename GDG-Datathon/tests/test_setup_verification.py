"""
Test suite to verify the complete Agri-Nexa project setup.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text

from app.main import app
from app.core.database import engine
from app.core.redis import redis_client


class TestProjectSetup:
    """Test class for project setup verification."""

    def test_fastapi_app_creation(self):
        """Test that FastAPI app can be created."""
        assert app is not None
        assert app.title == "Agri-Nexa API"

    def test_database_connection(self):
        """Test database connection and PostGIS extension."""
        with engine.connect() as conn:
            # Test basic connection
            result = conn.execute(text("SELECT 1"))
            assert result.fetchone()[0] == 1
            
            # Test PostGIS extension
            result = conn.execute(text("SELECT PostGIS_Version()"))
            postgis_version = result.fetchone()[0]
            assert "3.3" in postgis_version

    def test_redis_connection(self):
        """Test Redis connection and operations."""
        # Test ping
        assert redis_client.ping() is True
        
        # Test set/get operations
        test_key = "test_setup_key"
        test_value = "test_setup_value"
        
        redis_client.set(test_key, test_value)
        retrieved_value = redis_client.get(test_key)
        
        if isinstance(retrieved_value, bytes):
            retrieved_value = retrieved_value.decode()
            
        assert retrieved_value == test_value
        
        # Clean up
        redis_client.delete(test_key)

    def test_api_endpoints(self):
        """Test API endpoints."""
        client = TestClient(app)
        
        # Test root endpoint
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "Agri-Nexa API is running"
        assert data["version"] == "0.1.0"
        
        # Test health endpoint
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "agri-nexa-api"
        
        # Test API v1 health endpoint
        response = client.get("/api/v1/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["api_version"] == "v1"

    def test_ml_imports(self):
        """Test that ML libraries can be imported and used."""
        import lightgbm as lgb
        import numpy as np
        import pandas as pd
        from sklearn.model_selection import train_test_split
        
        # Create sample data
        X = np.random.rand(50, 3)
        y = np.random.rand(50)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train simple model
        train_data = lgb.Dataset(X_train, label=y_train)
        params = {'objective': 'regression', 'verbose': -1}
        model = lgb.train(params, train_data, num_boost_round=5)
        
        # Make predictions
        predictions = model.predict(X_test)
        
        assert len(predictions) == len(X_test)
        assert all(isinstance(p, (int, float)) for p in predictions)