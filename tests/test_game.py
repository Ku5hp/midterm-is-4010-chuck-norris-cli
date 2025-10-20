"""Tests for game functionality."""

import pytest
import json
from unittest.mock import patch, Mock, MagicMock
from src.game import ChuckNorrisGame

# Mock joke data for testing
MOCK_JOKE = {
    "id": "12345",
    "value": "Chuck Norris can divide by zero.",
    "url": "https://api.chucknorris.io/jokes/12345"
}

def test_game_initialization():
    """Test game initialization."""
    game = ChuckNorrisGame()
    assert game.score == 0
    assert game.jokes_seen == []
    assert game.favorite_jokes == []

@patch('builtins.input')
@patch('src.game.utils.format_joke')
def test_rate_joke(mock_format, mock_input):
    """Test joke rating functionality."""
    mock_format.return_value = "Formatted joke"
    mock_input.side_effect = ["4", "y"]  # Rating 4, save to favorites
    
    game = ChuckNorrisGame()
    rating = game.rate_joke(MOCK_JOKE)
    
    assert rating == 4
    assert game.score == 4
    assert len(game.jokes_seen) == 1
    assert len(game.favorite_jokes) == 1

@patch('builtins.input')
@patch('src.game.utils.format_joke')
def test_rate_joke_low_rating(mock_format, mock_input):
    """Test joke rating with low score (no save prompt)."""
    mock_format.return_value = "Formatted joke"
    mock_input.return_value = "2"  # Low rating
    
    game = ChuckNorrisGame()
    rating = game.rate_joke(MOCK_JOKE)
    
    assert rating == 2
    assert game.score == 2
    assert len(game.jokes_seen) == 1
    assert len(game.favorite_jokes) == 0  # Not saved due to low rating

@patch('builtins.input')
@patch('src.game.api.get_random_joke')
@patch('src.game.ChuckNorrisGame.rate_joke')
def test_play_random_mode(mock_rate, mock_api, mock_input):
    """Test random mode gameplay."""
    mock_api.return_value = MOCK_JOKE
    mock_rate.return_value = 5
    mock_input.return_value = ""  # Press enter
    
    game = ChuckNorrisGame()
    game.play_random_mode(num_jokes=2)
    
    assert mock_api.call_count == 2
    assert mock_rate.call_count == 2

@patch('builtins.input')
@patch('src.game.api.get_categories')
@patch('src.game.api.get_joke_by_category')
@patch('src.game.ChuckNorrisGame.rate_joke')
def test_play_category_challenge(mock_rate, mock_category_api, mock_categories, mock_input):
    """Test category challenge mode."""
    mock_categories.return_value = ["dev", "animal"]
    mock_category_api.return_value = MOCK_JOKE
    mock_rate.return_value = 4
    mock_input.side_effect = ["1", "", ""]  # Choose first category, press enter twice
    
    game = ChuckNorrisGame()
    game.play_category_challenge()
    
    assert mock_categories.called
    assert mock_category_api.call_count == 3  # 3 jokes per category challenge

@patch('builtins.input')
@patch('src.game.api.search_jokes')
@patch('src.game.ChuckNorrisGame.rate_joke')
@patch('src.game.random.choice')
def test_play_search_adventure(mock_choice, mock_rate, mock_search, mock_input):
    """Test search adventure mode."""
    mock_choice.return_value = "code"
    mock_search.return_value = {"total": 3, "result": [MOCK_JOKE, MOCK_JOKE, MOCK_JOKE]}
    mock_rate.return_value = 3
    mock_input.side_effect = ["", ""]  # Press enter twice
    
    game = ChuckNorrisGame()
    game.play_search_adventure()
    
    assert mock_search.called
    assert mock_rate.call_count == 3

def test_show_favorites_empty():
    """Test showing favorites when none are saved."""
    game = ChuckNorrisGame()
    # This should not raise an error
    game.show_favorites()

def test_show_favorites_with_jokes():
    """Test showing favorites with saved jokes."""
    game = ChuckNorrisGame()
    game.favorite_jokes = [MOCK_JOKE]
    # This should not raise an error
    game.show_favorites()

@patch('pathlib.Path')
@patch('builtins.open')
@patch('json.dump')
def test_save_favorites_to_file(mock_dump, mock_open, mock_path):
    """Test saving favorites to file."""
    game = ChuckNorrisGame()
    game.favorite_jokes = [MOCK_JOKE]
    game.score = 10
    game.jokes_seen = [MOCK_JOKE]
    
    mock_file = MagicMock()
    mock_open.return_value.__enter__.return_value = mock_file
    
    game.save_favorites_to_file("test.json")
    
    assert mock_dump.called

def test_save_favorites_empty():
    """Test saving favorites when none exist."""
    game = ChuckNorrisGame()
    # Should handle empty favorites gracefully
    game.save_favorites_to_file()

def test_show_stats():
    """Test showing game statistics."""
    game = ChuckNorrisGame()
    game.score = 15
    game.jokes_seen = [MOCK_JOKE, MOCK_JOKE, MOCK_JOKE]
    game.favorite_jokes = [MOCK_JOKE]
    
    # This should not raise an error
    game.show_stats()