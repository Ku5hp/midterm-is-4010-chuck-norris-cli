# Chuck Norris Jokes CLI Game 🤠

![Tests](https://github.com/Ku5hp/midterm-is-4010-chuck-norris-cli/workflows/Tests/badge.svg)
[![Python Version](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An interactive **Math + Chuck Norris Joke Game** that fetches jokes from the [Chuck Norris API](https://api.chucknorris.io/). Solve math problems correctly to earn hilarious Chuck Norris jokes as rewards!

## 🧮 Game Features

- **Math Problems**: Addition, subtraction, multiplication, and division
- **Joke Rewards**: Earn Chuck Norris jokes for correct answers
- **Score Tracking**: 10 points per correct answer
- **Accuracy Stats**: Track your math performance
- **Joke Collection**: Save all earned jokes to files
- **Easy Exit**: Type 'q' or 'quit' at any prompt to exit## 🕹️ Quick Start - Play the Math Game!

```bash
# Start the interactive math game (easiest!)
python -m src

# Or use launcher scripts
python chuck.py
./chuck

# Direct game command
python -m src game math
```

**Example gameplay:**

```
Welcome to the Math + Chuck Norris Joke game!
Type 'q' or 'quit' to exit at any prompt.

What is 15 + 23?
Your answer: 38
🎉 Correct! Here's your Chuck Norris joke reward:

🤠 Chuck Norris Joke:
Chuck Norris can divide by zero.
```

## Features

- � **Interactive Game Modes** with scoring and favorites
- �🎲 Get random Chuck Norris jokes
- 📝 List all available joke categories
- 🎯 Get jokes from specific categories
- 🔍 Search for jokes by keyword
- ⭐ Rate jokes and build your score
- 💾 Save favorite jokes to your collection
- 🏆 Track statistics and compete for high scores

## Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/Ku5hp/midterm-is-4010-chuck-norris-cli.git
   cd midterm-is-4010-chuck-norris-cli
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### 🎮 Game Mode (Recommended!)

Start the interactive game:

```bash
python -m src.main game
```

This opens an interactive menu where you can:

- Play different game modes
- Rate jokes and earn points
- Save your favorites
- View your statistics

### 🎯 Direct Game Commands

```bash
# Play random joke rating game (5 jokes)
python -m src.main game random

# Challenge yourself with category-specific jokes
python -m src.main game category

# Go on a search adventure with mystery themes
python -m src.main game search

# View your saved favorite jokes
python -m src.main game favorites
```

### 📋 Original CLI Commands

For quick one-off joke fetching:

- Get a random joke:

  ```bash
  python -m src.main random
  ```

- List all categories:

  ```bash
  python -m src.main categories
  ```

- Get a joke from a specific category:

  ```bash
  python -m src.main category dev
  ```

- Search for jokes:

  ```bash
  python -m src.main search "python"
  ```

- Save a joke to file:
  ```bash
  python -m src.main save --file my_joke.json
  ```

## Development

### Running Tests

Run tests using pytest:

```bash
pytest tests/ -v
```

### Project Structure

```
chuck-norris-cli/
├── src/
│   ├── __init__.py
│   ├── main.py      # CLI entry point
│   ├── api.py       # API interaction
│   └── utils.py     # Helper functions
├── tests/
│   ├── __init__.py
│   ├── test_api.py
│   └── test_main.py
└── requirements.txt
```

## API Documentation

This project uses the [Chuck Norris API](https://api.chucknorris.io/), a free API that doesn't require authentication.

Key endpoints used:

- `/jokes/random` - Get a random joke
- `/jokes/categories` - List all categories
- `/jokes/random?category={category}` - Get a joke from category
- `/jokes/search?query={query}` - Search jokes

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Credits

- [Chuck Norris API](https://api.chucknorris.io/) for providing the jokes
- Built with Python and [requests](https://requests.readthedocs.io/)
- Testing with [pytest](https://docs.pytest.org/)
