"""Tests for API functionality."""

import pytest
import requests
from unittest.mock import Mock, patch
from src import api

# Mock responses for different API endpoints
MOCK_JOKE = {
    "id": "12345",
    "value": "Chuck Norris can divide by zero.",
    "url": "https://api.chucknorris.io/jokes/12345"
}

MOCK_CATEGORIES = ["animal", "career", "dev"]

MOCK_SEARCH_RESULTS = {
    "total": 1,
    "result": [MOCK_JOKE]
}

def test_get_random_joke():
    """Test fetching a random joke."""
    with patch('src.api.requests.get') as mock_get:
        mock_response = Mock()
        mock_response.json.return_value = MOCK_JOKE
        mock_get.return_value = mock_response
        
        result = api.get_random_joke()
        assert result == MOCK_JOKE
        mock_get.assert_called_once_with(f"{api.BASE_URL}/random")

def test_get_categories():
    """Test fetching categories."""
    with patch('src.api.requests.get') as mock_get:
        mock_response = Mock()
        mock_response.json.return_value = MOCK_CATEGORIES
        mock_get.return_value = mock_response
        
        result = api.get_categories()
        assert result == MOCK_CATEGORIES
        mock_get.assert_called_once_with(f"{api.BASE_URL}/categories")

def test_get_joke_by_category():
    """Test fetching a joke by category."""
    category = "dev"
    with patch('src.api.requests.get') as mock_get:
        mock_response = Mock()
        mock_response.json.return_value = MOCK_JOKE
        mock_get.return_value = mock_response
        
        result = api.get_joke_by_category(category)
        assert result == MOCK_JOKE
        mock_get.assert_called_once_with(
            f"{api.BASE_URL}/random",
            params={"category": category}
        )

def test_search_jokes():
    """Test searching for jokes."""
    query = "zero"
    with patch('src.api.requests.get') as mock_get:
        mock_response = Mock()
        mock_response.json.return_value = MOCK_SEARCH_RESULTS
        mock_get.return_value = mock_response
        
        result = api.search_jokes(query)
        assert result == MOCK_SEARCH_RESULTS
        mock_get.assert_called_once_with(
            f"{api.BASE_URL}/search",
            params={"query": query}
        )

def test_api_error_handling():
    """Test error handling for API requests."""
    with patch('src.api.requests.get') as mock_get:
        mock_get.side_effect = requests.RequestException("API Error")
        
        with pytest.raises(Exception) as excinfo:
            api.get_random_joke()
        assert "Failed to fetch random joke" in str(excinfo.value)