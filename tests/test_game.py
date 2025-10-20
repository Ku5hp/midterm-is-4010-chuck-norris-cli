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
    assert game.correct_answers == 0
    assert game.total_questions == 0
    assert game.jokes_earned == []

def test_generate_math_question():
    """Test math question generation."""
    game = ChuckNorrisGame()
    question, answer = game.generate_math_question()
    
    # Should return a question string and numeric answer
    assert isinstance(question, str)
    assert isinstance(answer, int)

@patch('builtins.input')
def test_ask_math_question_correct(mock_input):
    """Test asking math question with correct answer."""
    mock_input.return_value = "10"  # User answer
    
    game = ChuckNorrisGame()
    # Mock the question generation to return a predictable result
    game.generate_math_question = lambda: ("5 + 5", 10)
    
    result = game.ask_math_question()
    assert result is True
    assert game.correct_answers == 1
    assert game.total_questions == 1

@patch('builtins.input')  
def test_ask_math_question_wrong(mock_input):
    """Test asking math question with wrong answer."""
    mock_input.return_value = "15"  # Wrong answer
    
    game = ChuckNorrisGame()
    game.generate_math_question = lambda: ("5 + 5", 10)
    
    result = game.ask_math_question()
    assert result is False
    assert game.correct_answers == 0
    assert game.total_questions == 1

@patch('builtins.input')
def test_ask_math_question_quit(mock_input):
    """Test quitting during math question."""
    mock_input.return_value = "q"
    
    game = ChuckNorrisGame()
    result = game.ask_math_question()
    assert result == 'quit'

@patch('builtins.input')
@patch('src.game.ChuckNorrisGame.ask_math_question')
@patch('src.game.ChuckNorrisGame.show_joke_reward')
def test_play_math_game(mock_show_joke, mock_ask_question, mock_input):
    """Test math game mode."""
    mock_ask_question.side_effect = [True, False, True]  # Correct, wrong, correct
    mock_input.return_value = ""  # Press enter
    
    game = ChuckNorrisGame()
    game.play_math_game(num_questions=3)
    
    assert mock_ask_question.call_count == 3
    assert mock_show_joke.call_count == 2  # Only called for correct answers

@patch('src.game.api.get_random_joke')
@patch('src.game.utils.format_joke')
def test_show_joke_reward(mock_format, mock_api):
    """Test showing joke reward."""
    mock_api.return_value = MOCK_JOKE
    mock_format.return_value = "Formatted joke"
    
    game = ChuckNorrisGame()
    initial_score = game.score
    
    game.show_joke_reward()
    
    assert mock_api.called
    assert game.score == initial_score + 10  # Should add 10 points
    assert len(game.jokes_earned) == 1

def test_show_earned_jokes_empty():
    """Test showing earned jokes when none are saved."""
    game = ChuckNorrisGame()
    # This should not raise an error
    game.show_earned_jokes()

def test_show_earned_jokes_with_jokes():
    """Test showing earned jokes with saved jokes."""
    game = ChuckNorrisGame()
    game.jokes_earned = [MOCK_JOKE]
    # This should not raise an error
    game.show_earned_jokes()

@patch('pathlib.Path')
@patch('builtins.open')
@patch('json.dump')
def test_save_earned_jokes_to_file(mock_dump, mock_open, mock_path):
    """Test saving earned jokes to file."""
    game = ChuckNorrisGame()
    game.jokes_earned = [MOCK_JOKE]
    game.score = 10
    game.total_questions = 1
    game.correct_answers = 1
    
    mock_file = MagicMock()
    mock_open.return_value.__enter__.return_value = mock_file
    
    game.save_earned_jokes_to_file("test.json")
    
    assert mock_dump.called

def test_save_earned_jokes_empty():
    """Test saving earned jokes when none exist."""
    game = ChuckNorrisGame()
    # Should handle empty jokes gracefully
    game.save_earned_jokes_to_file()

def test_show_stats():
    """Test showing game statistics."""
    game = ChuckNorrisGame()
    game.score = 30
    game.total_questions = 3
    game.correct_answers = 2
    game.jokes_earned = [MOCK_JOKE, MOCK_JOKE]
    
    # This should not raise an error
    game.show_stats()