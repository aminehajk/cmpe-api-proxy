"""
Test module for utility functions
"""
from unittest.mock import Mock
from fastapi.responses import JSONResponse
from requests import Response
from utils import generate_json_response


def test_generate_json_response():
    # Mock the Response object
    mock_resp = Mock(spec=Response)
    mock_resp.json.return_value = {"key": "value"}
    mock_resp.status_code = 200
    mock_resp.headers = {"Content-Type": "application/json"}
    
    # Call the function
    json_response = generate_json_response(mock_resp)
    
    # Assert the response type
    assert isinstance(json_response, JSONResponse)
    
    # Assert the content
    assert json_response.body == b'{"key":"value"}'  # FastAPI encodes the content to JSON.
    
    # Assert the status code
    assert json_response.status_code == 200
    
    # Assert the headers
    assert json_response.headers["Content-Type"] == "application/json"