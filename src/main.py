"""Chuck Norris Jokes CLI - Main entry point."""

import argparse
import sys
from . import api
from . import utils
from . import game

def create_parser():
    """Create the command line argument parser."""
    parser = argparse.ArgumentParser(
        description="Chuck Norris Jokes CLI - Fetch and manage Chuck Norris jokes",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Game commands
    game_parser = subparsers.add_parser("game", help="Start interactive math + joke game")
    game_subparsers = game_parser.add_subparsers(dest="game_mode", help="Game modes")
    
    game_subparsers.add_parser("math", help="Play math game (solve problems to earn jokes)")
    game_subparsers.add_parser("jokes", help="View your earned jokes")
    game_subparsers.add_parser("stats", help="View your game statistics")
    
    # Original CLI commands
    subparsers.add_parser("random", help="Get a random Chuck Norris joke")
    subparsers.add_parser("categories", help="List all available joke categories")
    
    category_parser = subparsers.add_parser("category", help="Get a random joke from a specific category")
    category_parser.add_argument("name", help="The category name")
    
    search_parser = subparsers.add_parser("search", help="Search for jokes containing specific text")
    search_parser.add_argument("query", help="The search query")
    
    save_parser = subparsers.add_parser("save", help="Save the last fetched joke to a file")
    save_parser.add_argument("--file", help="The filename to save to (optional)")
    
    return parser

def main():
    """Main entry point for the CLI."""
    parser = create_parser()
    args = parser.parse_args()
    
    # If no command provided, start the interactive math game
    if not args.command:
        chuck_game = game.ChuckNorrisGame()
        chuck_game.display_welcome()
        
        while True:
            print("\n🎮 GAME MENU:")
            print("1. Play Math Game (5 questions)")
            print("2. Play Math Game (10 questions)")
            print("3. View Earned Jokes")
            print("4. Save Earned Jokes to File")
            print("5. Show Stats")
            print("6. Exit Game")
            
            choice = input("\nChoose an option (1-6): ").strip()
            
            if choice == "1":
                chuck_game.play_math_game(5)
            elif choice == "2":
                chuck_game.play_math_game(10)
            elif choice == "3":
                chuck_game.show_earned_jokes()
            elif choice == "4":
                chuck_game.save_earned_jokes_to_file()
            elif choice == "5":
                chuck_game.show_stats()
            elif choice == "6":
                print("\n👋 Thanks for playing! Chuck Norris approves of your math skills! 🤠")
                return
            else:
                print("Invalid choice! Please enter 1-6.")
        return
    
    try:
        # Game mode commands
        if args.command == "game":
            chuck_game = game.ChuckNorrisGame()
            chuck_game.display_welcome()
            
            if not args.game_mode:
                # Interactive menu
                while True:
                    print("\n🎮 GAME MENU:")
                    print("1. Play Math Game (5 questions)")
                    print("2. Play Math Game (10 questions)")
                    print("3. View Earned Jokes")
                    print("4. Save Earned Jokes to File")
                    print("5. Show Stats")
                    print("6. Exit Game")
                    
                    choice = input("\nChoose an option (1-6): ").strip()
                    
                    if choice == "1":
                        chuck_game.play_math_game(5)
                    elif choice == "2":
                        chuck_game.play_math_game(10)
                    elif choice == "3":
                        chuck_game.show_earned_jokes()
                    elif choice == "4":
                        chuck_game.save_earned_jokes_to_file()
                    elif choice == "5":
                        chuck_game.show_stats()
                    elif choice == "6":
                        print("\n👋 Thanks for playing! Chuck Norris approves of your math skills! 🤠")
                        break
                    else:
                        print("Invalid choice! Please enter 1-6.")
                        
            elif args.game_mode == "math":
                chuck_game.play_math_game()
            elif args.game_mode == "jokes":
                chuck_game.show_earned_jokes()
            elif args.game_mode == "stats":
                chuck_game.show_stats()
        
        # Original CLI commands
        elif args.command == "random":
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