"""Tests for main CLI functionality."""

import pytest
from unittest.mock import patch, Mock
import sys
import json
from pathlib import Path
from src.main import main, create_parser
from src import utils

# Mock joke data for testing
MOCK_JOKE = {
    "id": "12345",
    "value": "Chuck Norris can divide by zero.",
    "url": "https://api.chucknorris.io/jokes/12345"
}

@pytest.fixture
def mock_api():
    """Fixture to patch all API calls."""
    with patch('src.api.get_random_joke') as mock_random, \
         patch('src.api.get_categories') as mock_categories, \
         patch('src.api.get_joke_by_category') as mock_category, \
         patch('src.api.search_jokes') as mock_search:
        
        mock_random.return_value = MOCK_JOKE
        mock_categories.return_value = ["dev", "animal"]
        mock_category.return_value = MOCK_JOKE
        mock_search.return_value = {"total": 1, "result": [MOCK_JOKE]}
        
        yield {
            "random": mock_random,
            "categories": mock_categories,
            "category": mock_category,
            "search": mock_search
        }

def test_random_command(mock_api, capsys):
    """Test the random joke command."""
    with patch.object(sys, 'argv', ['chuck', 'random']):
        main()
        captured = capsys.readouterr()
        assert MOCK_JOKE['value'] in captured.out
        mock_api['random'].assert_called_once()

def test_categories_command(mock_api, capsys):
    """Test the categories command."""
    with patch.object(sys, 'argv', ['chuck', 'categories']):
        main()
        captured = capsys.readouterr()
        assert "dev" in captured.out
        assert "animal" in captured.out
        mock_api['categories'].assert_called_once()

def test_category_command(mock_api, capsys):
    """Test getting a joke from a specific category."""
    with patch.object(sys, 'argv', ['chuck', 'category', 'dev']):
        main()
        captured = capsys.readouterr()
        assert MOCK_JOKE['value'] in captured.out
        mock_api['category'].assert_called_once_with('dev')

def test_search_command(mock_api, capsys):
    """Test searching for jokes."""
    with patch.object(sys, 'argv', ['chuck', 'search', 'zero']):
        main()
        captured = capsys.readouterr()
        assert MOCK_JOKE['value'] in captured.out
        mock_api['search'].assert_called_once_with('zero')

def test_save_command(mock_api, tmp_path):
    """Test saving a joke to file."""
    filename = tmp_path / "test_joke.json"
    with patch.object(sys, 'argv', ['chuck', 'save', '--file', str(filename)]):
        main()
        assert filename.exists()
        with open(filename) as f:
            saved_joke = json.load(f)
            assert saved_joke == MOCK_JOKE

@patch('builtins.input')
def test_main_without_command(mock_input, capsys):
    """Test running without a command starts the game."""
    mock_input.return_value = "6"  # Exit game
    
    with patch.object(sys, 'argv', ['chuck']):
        main()
        captured = capsys.readouterr()
        assert "Welcome to the Math + Chuck Norris Joke game!" in captured.out