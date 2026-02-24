Feature: Health Check Endpoint
  As a system administrator
  I want a health check endpoint
  So that I can verify the service is running properly

  Scenario: Health endpoint returns success status
    When I make a GET request to "/health"
    Then the response status code should be 200
    And the response Content-Type should be "application/json"
    And the response body should contain JSON with "status" field set to "ok"

  Scenario: Health endpoint responds quickly
    When I make a GET request to "/health"
    Then the response should be received within 1 second

  Scenario: Health endpoint does not require authentication
    When I make an unauthenticated GET request to "/health"
    Then the response status code should be 200
    And the response should not contain authentication errors