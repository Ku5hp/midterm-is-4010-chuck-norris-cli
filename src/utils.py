"""Utility functions for the Chuck Norris Jokes CLI."""

import json
from pathlib import Path

def save_joke_to_file(joke_data, filename=None):
    """
    Save a joke to a JSON file.

    Parameters
    ----------
    joke_data : dict
        The joke data to save
    filename : str, optional
        The filename to save to. If not provided, uses 'joke_{id}.json'

    Returns
    -------
    str
        The path to the saved file

    Raises
    ------
    IOError
        If the file cannot be written
    """
    if not filename:
        filename = f"joke_{joke_data.get('id', 'unknown')}.json"
    
    try:
        file_path = Path(filename)
        with file_path.open('w', encoding='utf-8') as f:
            json.dump(joke_data, f, indent=2)
        return str(file_path.absolute())
    except IOError as e:
        raise Exception(f"Failed to save joke to file: {str(e)}") from e

def format_joke(joke_data):
    """
    Format joke data for display.

    Parameters
    ----------
    joke_data : dict
        The joke data to format

    Returns
    -------
    str
        Formatted joke text for display
    """
    return f"""
🤠 Chuck Norris Joke:
{joke_data['value']}

ID: {joke_data['id']}
URL: {joke_data['url']}
"""