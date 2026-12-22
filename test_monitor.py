import requests

from app.monitor import classify_status
from app.monitor import calculate_uptime
from app.monitor import classify_performance
from unittest.mock import patch, Mock
from app.monitor import check_api
import pytest

test_cases = [
    (201, "Healthy"),
    (204, "Healthy"),
    (302, "Unhealthy"),
    (500, "Critical"),
    ("Timeout", "Unhealthy"),
    ("Connection Error", "Unreachable"),
    ("Request Error", "Error")
]

uptime_cases = [
    (10, 10, 100.0),
    (10, 8, 80.0),
    (10, 5, 50.0),
    (10, 0, 0.0),
    (0, 0, 0.0)
]

classify_performance_cases = [
    (100, "Fast"),
    (199, "Fast"),
    (200, "Normal"),
    (450, "Normal"),
    (500, "Slow"),
    (900, "Slow"),
    (1000, "Critical"),
    (1500, "Critical")
]

@pytest.mark.parametrize("input_value,expected", test_cases)
def test_status(input_value, expected):
    result = classify_status(input_value)
    assert result == expected

@pytest.mark.parametrize("uptime,total,expected", uptime_cases)
def test_uptime(uptime, total, expected):
    result = calculate_uptime(uptime, total)
    assert result == expected

@pytest.mark.parametrize("response_time, expected", classify_performance_cases)
def test_classify_performance(response_time, expected):
    result = classify_performance(response_time)
    assert result == expected

@patch("app.monitor.requests.get")
def test_check_api_success(mock_get):

    mock_response = Mock()
    mock_response.status_code = 200

    mock_get.return_value = mock_response

    result = check_api("https://example.com")

    mock_get.assert_called_once_with("https://example.com", timeout=5)
    assert result["status_code"] == 200

@patch("app.monitor.requests.get")
def test_check_api_timeout(mock_get):
    mock_get.side_effect = requests.exceptions.Timeout

    result = check_api("https://example.com")

    mock_get.assert_called_once_with("https://example.com", timeout=5)
    assert result["status_code"] == "Timeout"

@patch("app.monitor.requests.get")
def test_check_api_connection_error(mock_get):
    mock_get.side_effect = requests.exceptions.ConnectionError

    result = check_api("https://example.com")

    mock_get.assert_called_once_with("https://example.com", timeout=5)
    assert result["status_code"] == "Connection Error"


@patch("app.monitor.requests.get")
def test_check_api_request_error(mock_get):
    mock_get.side_effect = requests.exceptions.RequestException

    result = check_api("https://example.com")

    mock_get.assert_called_once_with("https://example.com", timeout=5)
    assert result["status_code"] == "Request Error"

@patch("app.monitor.requests.get")
@patch( "app.monitor.time.perf_counter")
def test_check_api_response_time(mock_timer, mock_get):
    mock_response = Mock()
    mock_response.status_code = 200

    mock_timer.side_effect = [10.0, 10.5]  # Simulate a response time of 0.5 seconds
    mock_get.return_value = mock_response
    
    result = check_api("https://example.com")

    mock_get.assert_called_once_with("https://example.com", timeout=5)
    assert result["status_code"] == 200

    assert "response_time" in result
    assert isinstance(result["response_time"], float)
    assert result["response_time"] == 500.0  # 0.5 seconds converted to milliseconds


@patch("app.monitor.requests.get")
def test_check_api_timeout_Logging(mock_get, caplog):
    mock_get.side_effect = requests.exceptions.Timeout
    
    result = check_api("https://example.com")
    
    assert result["status_code"] == "Timeout"
    assert "API request timed out: https://example.com" in caplog.text
    assert any(record.levelname == "WARNING" for record in caplog.records)

@patch("app.monitor.requests.get")
def test_check_api_connection_error_logging(mock_get, caplog):
    mock_get.side_effect = requests.exceptions.ConnectionError
        
    result = check_api("https://example.com")
        
    assert result["status_code"] == "Connection Error"
    assert "API request failed due to connection error: https://example.com" in caplog.text
    assert any(record.levelname == "ERROR" for record in caplog.records)

@patch("app.monitor.requests.get")
def test_check_api_request_error_logging(mock_get, caplog):
    mock_get.side_effect = requests.exceptions.RequestException

    result = check_api("https://example.com")

    assert result["status_code"] == "Request Error"
    assert "API request failed due to an unexpected error: https://example.com" in caplog.text
    assert any(record.levelname == "ERROR" for record in caplog.records)        


