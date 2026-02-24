Feature: Health Check Endpoint
  As a system administrator or monitoring service
  I want a health check endpoint
  So that I can verify the service is running and healthy

  Scenario: Health check endpoint returns successful response
    Given the FastAPI service is running
    When I make a GET request to "/health"
    Then I should receive a 200 status code
    And the response should have "Content-Type" header "application/json"
    And the response body should be JSON with "status" field set to "ok"

  Scenario: Health check endpoint responds quickly
    Given the FastAPI service is running
    When I make a GET request to "/health"
    Then the response should be received within 1 second

  Scenario: Health check endpoint requires no authentication
    Given the FastAPI service is running
    When I make a GET request to "/health" without authentication headers
    Then I should receive a 200 status code
    And the response body should be JSON with "status" field set to "ok"