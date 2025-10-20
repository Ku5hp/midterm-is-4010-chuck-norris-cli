# Chuck Norris Jokes CLI

![Tests](https://github.com/Ku5hp/midterm-is-4010-chuck-norris-cli/workflows/Tests/badge.svg)
[![Python Version](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A command-line interface for fetching, searching, and managing Chuck Norris jokes from the [Chuck Norris API](https://api.chucknorris.io/).

## Features

- 🎲 Get random Chuck Norris jokes
- 📝 List all available joke categories
- 🎯 Get jokes from specific categories
- 🔍 Search for jokes by keyword
- 💾 Save jokes to files for later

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

Run the CLI using Python's module syntax:

```bash
python -m src.main [command] [options]
```

Available commands:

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
