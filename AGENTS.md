# Chuck Norris Jokes CLI

## Project Overview

A command-line interface (CLI) tool that interacts with the Chuck Norris API to fetch and display jokes. Users can get random jokes, list categories, search for specific jokes, and save their favorites.

## API Integration

- **API:** Chuck Norris API
- **Base URL:** https://api.chucknorris.io/
- **Key Endpoints:**
  - `/jokes/random` - Get a random joke
  - `/jokes/categories` - List all categories
  - `/jokes/random?category={category}` - Get a random joke from category
  - `/jokes/search?query={query}` - Search jokes

## CLI Commands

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
- `tests/test_*.py` - Test files with mocked API calls

## Standards

- Use docstrings for all functions (NumPy style)
- Follow PEP 8 style guidelines
- Implement comprehensive error handling
- Mock all API calls in tests
