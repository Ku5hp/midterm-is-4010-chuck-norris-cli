# Chuck Norris Jokes CLI Game

## Project Overview

An interactive **Math + Chuck Norris Joke Game** that combines math problem-solving with humor rewards. Users solve randomly generated math problems (addition, subtraction, multiplication, division) and earn Chuck Norris jokes as rewards for correct answers. The project includes both the math game and traditional CLI joke commands.

## Game Features

- **Math Problem Generation**: Randomly generated arithmetic questions
- **Joke Rewards**: Earn Chuck Norris jokes for correct answers
- **Score System**: 10 points per correct answer
- **Accuracy Tracking**: Monitor performance with statistics
- **Joke Collection**: Save earned jokes to JSON files
- **Easy Exit**: Type 'q' or 'quit' to exit anytime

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

- `chuck` or `chuck game` - Start interactive math game menu
- `chuck game math` - Play math game (solve problems to earn jokes)
- `chuck game jokes` - View earned jokes collection
- `chuck game stats` - View game statistics and accuracy### Traditional CLI Commands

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
