"""API interaction module for Chuck Norris jokes."""

import requests

BASE_URL = "https://api.chucknorris.io/jokes"

def get_random_joke():
    """
    Fetch a random Chuck Norris joke.

    Returns
    -------
    dict
        A dictionary containing the joke data with keys:
        'value' (str): The joke text
        'id' (str): Unique joke identifier
        'url' (str): URL to the joke

    Raises
    ------
    requests.RequestException
        If the API request fails
    """
    try:
        response = requests.get(f"{BASE_URL}/random")
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise Exception(f"Failed to fetch random joke: {str(e)}") from e

def get_categories():
    """
    Fetch all available joke categories.

    Returns
    -------
    list
        List of category names (strings)

    Raises
    ------
    requests.RequestException
        If the API request fails
    """
    try:
        response = requests.get(f"{BASE_URL}/categories")
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise Exception(f"Failed to fetch categories: {str(e)}") from e

def get_joke_by_category(category):
    """
    Fetch a random joke from a specific category.

    Parameters
    ----------
    category : str
        The category name to fetch a joke from

    Returns
    -------
    dict
        A dictionary containing the joke data

    Raises
    ------
    requests.RequestException
        If the API request fails
    ValueError
        If the category is invalid
    """
    try:
        response = requests.get(f"{BASE_URL}/random", params={"category": category})
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise Exception(f"Failed to fetch joke from category '{category}': {str(e)}") from e

def search_jokes(query):
    """
    Search for jokes containing specific text.

    Parameters
    ----------
    query : str
        The search query string

    Returns
    -------
    dict
        A dictionary containing search results with 'total' count and 'result' list

    Raises
    ------
    requests.RequestException
        If the API request fails
    """
    try:
        response = requests.get(f"{BASE_URL}/search", params={"query": query})
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise Exception(f"Failed to search jokes: {str(e)}") from e