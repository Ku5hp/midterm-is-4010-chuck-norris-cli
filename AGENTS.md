# Chuck Norris Jokes CLI Game

## Project Overview

An interactive command-line game that interacts with the Chuck Norris API to fetch, rate, and collect jokes. Users can play different game modes, rate jokes to earn points, save favorites, and compete for high scores. The project includes both game functionality and traditional CLI commands.

## Game Features

- **Interactive Game Modes**: Random mode, category challenge, search adventure
- **Rating System**: Rate jokes 1-5 stars and earn points
- **Favorites Collection**: Save highly-rated jokes to your collection
- **Score Tracking**: Build up your score and compete for high scores
- **Statistics**: Track your progress and see your game stats
- **File Export**: Save your favorite jokes to JSON files

## API Integration

- **API:** Chuck Norris API
- **Base URL:** https://api.chucknorris.io/
- **Key Endpoints:**
  - `/jokes/random` - Get a random joke
  - `/jokes/categories` - List all categories
  - `/jokes/random?category={category}` - Get a random joke from category
  - `/jokes/search?query={query}` - Search jokes

## CLI Commands

### Game Commands

- `chuck game` - Start interactive game menu
- `chuck game random` - Play random joke rating mode (5 jokes)
- `chuck game category` - Play category challenge mode
- `chuck game search` - Play search adventure mode
- `chuck game favorites` - View saved favorite jokes

### Traditional CLI Commands

- `chuck random` - Get a random Chuck Norris joke
- `chuck categories` - List all available joke categories
- `chuck category NAME` - Get a random joke from a specific category
- `chuck search QUERY` - Search for jokes containing specific text
- `chuck save [--file FILENAME]` - Save the last fetched joke to a file

## Technical Stack

- Python 3.10+
- `argparse` for CLI argument parsing
- `requests` library for API calls
- `pytest` for testing (with unittest.mock)
- GitHub Actions for CI/CD

## Code Organization

- `src/main.py` - CLI entry point with argparse setup
- `src/api.py` - API interaction functions
- `src/utils.py` - Helper functions for file operations
- `src/game.py` - Interactive game modes and scoring system
- `tests/test_*.py` - Test files with mocked API calls

## Standards

- Use docstrings for all functions (NumPy style)
- Follow PEP 8 style guidelines
- Implement comprehensive error handling
- Mock all API calls in tests
