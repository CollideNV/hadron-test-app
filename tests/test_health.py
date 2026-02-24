"""Tests for the health check endpoint."""

import time
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health_endpoint_exists():
    """Test that GET /health endpoint exists and is accessible."""
    response = client.get("/health")
    # This should fail since the endpoint doesn't exist yet
    assert response.status_code == 200


def test_health_endpoint_returns_json_with_ok_status():
    """Test that health endpoint returns JSON with status field set to 'ok'."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    
    data = response.json()
    assert "status" in data
    assert data["status"] == "ok"


def test_health_endpoint_content_type_is_json():
    """Test that health endpoint returns application/json content type."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"


def test_health_endpoint_responds_quickly():
    """Test that health endpoint responds within 1 second."""
    start_time = time.time()
    response = client.get("/health")
    end_time = time.time()
    
    response_time = end_time - start_time
    assert response_time < 1.0
    assert response.status_code == 200


def test_health_endpoint_no_authentication_required():
    """Test that health endpoint does not require authentication."""
    # Making request without any authentication headers
    response = client.get("/health")
    assert response.status_code == 200
    
    # Should not return authentication-related error codes
    assert response.status_code != 401  # Unauthorized
    assert response.status_code != 403  # Forbidden
    
    # Response should not contain authentication error messages
    if response.headers.get("content-type") == "application/json":
        data = response.json()
        # Check that there are no common auth error fields
        assert "error" not in data or "auth" not in str(data.get("error", "")).lower()
        assert "unauthorized" not in str(data).lower()
        assert "forbidden" not in str(data).lower()


def test_health_endpoint_response_structure():
    """Test the complete response structure of the health endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    
    data = response.json()
    # Must contain status field
    assert isinstance(data, dict)
    assert "status" in data
    assert data["status"] == "ok"