"""Tests for the health check endpoint."""

import time
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health_check_endpoint_exists_and_returns_200():
    """Test that GET /health endpoint exists and returns 200 status code."""
    response = client.get("/health")
    assert response.status_code == 200


def test_health_check_returns_correct_json_response():
    """Test that GET /health returns JSON with status field set to 'ok'."""
    response = client.get("/health")
    assert response.status_code == 200
    
    # Verify response is JSON
    data = response.json()
    
    # Verify response contains status field set to 'ok'
    assert "status" in data
    assert data["status"] == "ok"


def test_health_check_has_correct_content_type():
    """Test that GET /health returns correct Content-Type header."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"


def test_health_check_responds_quickly():
    """Test that GET /health responds within 1 second."""
    start_time = time.time()
    response = client.get("/health")
    end_time = time.time()
    
    response_time = end_time - start_time
    
    assert response.status_code == 200
    assert response_time < 1.0  # Response should be under 1 second


def test_health_check_no_authentication_required():
    """Test that GET /health works without authentication headers."""
    # Make request without any authentication headers
    response = client.get("/health")
    
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert data["status"] == "ok"


def test_health_check_complete_response_structure():
    """Test the complete structure of the health check response."""
    response = client.get("/health")
    
    # Verify status code
    assert response.status_code == 200
    
    # Verify headers
    assert response.headers["content-type"] == "application/json"
    
    # Verify response body structure
    data = response.json()
    assert isinstance(data, dict)
    assert "status" in data
    assert data["status"] == "ok"