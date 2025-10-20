"""Chuck Norris Jokes CLI - Main entry point."""

import argparse
import sys
from . import api
from . import utils

def create_parser():
    """Create the command line argument parser."""
    parser = argparse.ArgumentParser(
        description="Chuck Norris Jokes CLI - Fetch and manage Chuck Norris jokes",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Random joke command
    subparsers.add_parser("random", help="Get a random Chuck Norris joke")
    
    # Categories command
    subparsers.add_parser("categories", help="List all available joke categories")
    
    # Category joke command
    category_parser = subparsers.add_parser("category", help="Get a random joke from a specific category")
    category_parser.add_argument("name", help="The category name")
    
    # Search command
    search_parser = subparsers.add_parser("search", help="Search for jokes containing specific text")
    search_parser.add_argument("query", help="The search query")
    
    # Save command
    save_parser = subparsers.add_parser("save", help="Save the last fetched joke to a file")
    save_parser.add_argument("--file", help="The filename to save to (optional)")
    
    return parser

def main():
    """Main entry point for the CLI."""
    parser = create_parser()
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    try:
        if args.command == "random":
            joke = api.get_random_joke()
            print(utils.format_joke(joke))
            
        elif args.command == "categories":
            categories = api.get_categories()
            print("\nAvailable categories:")
            for category in categories:
                print(f"- {category}")
            
        elif args.command == "category":
            joke = api.get_joke_by_category(args.name)
            print(utils.format_joke(joke))
            
        elif args.command == "search":
            results = api.search_jokes(args.query)
            print(f"\nFound {results['total']} jokes:")
            for joke in results['result']:
                print("\n" + "=" * 80)
                print(utils.format_joke(joke))
            
        elif args.command == "save":
            # For save command, we need a joke to save
            joke = api.get_random_joke()
            filepath = utils.save_joke_to_file(joke, args.file)
            print(f"Saved joke to: {filepath}")
            print("\nJoke content:")
            print(utils.format_joke(joke))
            
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()