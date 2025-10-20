"""Game functionality for Chuck Norris CLI."""

import random
import time
from . import api
from . import utils

class ChuckNorrisGame:
    """A fun interactive game with Chuck Norris jokes."""
    
    def __init__(self):
        self.score = 0
        self.jokes_seen = []
        self.favorite_jokes = []
        
    def display_welcome(self):
        """Display welcome message."""
        print(r"""
🤠 WELCOME TO THE CHUCK NORRIS JOKE GAME! 🤠
        
        _______________
       |@@@@|     |####|
       |@@@@|     |####|
       |@@@@|     |####|
        \@@@@|     |####/
         \@@@|     |###/
          `@@|_____|##'
               (O)
            .-'''''-.
          .'  * * *  `.
         :  *       *  :
        : ~  C H U C K  ~ :
        : ~             ~ :
         :  *    N O R   *  :
          `. * R I S * .'
            `-._____.-'

Rules:
- Rate jokes from 1-5 stars
- Earn points for rating jokes
- Collect your favorite jokes
- Compete for high scores!
""")

    def rate_joke(self, joke):
        """Allow user to rate a joke and add to score."""
        print("\n" + "="*60)
        print(utils.format_joke(joke))
        print("="*60)
        
        while True:
            try:
                rating = input("\n🌟 Rate this joke (1-5 stars): ")
                rating = int(rating)
                if 1 <= rating <= 5:
                    break
                else:
                    print("Please enter a number between 1 and 5!")
            except ValueError:
                print("Please enter a valid number!")
        
        # Add to score based on rating
        self.score += rating
        self.jokes_seen.append(joke)
        
        # If highly rated, ask if they want to save it
        if rating >= 4:
            save = input("💾 Save this joke to favorites? (y/n): ").lower()
            if save.startswith('y'):
                self.favorite_jokes.append(joke)
                print("✅ Added to favorites!")
        
        print(f"⭐ You rated: {rating} stars | 🏆 Total Score: {self.score}")
        return rating

    def play_random_mode(self, num_jokes=5):
        """Play random joke mode."""
        print(f"\n🎲 RANDOM MODE: Rating {num_jokes} random jokes!")
        
        for i in range(1, num_jokes + 1):
            print(f"\n--- Joke {i}/{num_jokes} ---")
            try:
                joke = api.get_random_joke()
                rating = self.rate_joke(joke)
                
                if i < num_jokes:
                    input("\nPress Enter for next joke...")
                    
            except Exception as e:
                print(f"❌ Error fetching joke: {e}")
                continue
        
        self.show_round_summary()

    def play_category_challenge(self):
        """Play category challenge mode."""
        print("\n🎯 CATEGORY CHALLENGE MODE!")
        
        try:
            categories = api.get_categories()
            print("\nAvailable categories:")
            for i, cat in enumerate(categories, 1):
                print(f"{i:2d}. {cat}")
            
            while True:
                try:
                    choice = input(f"\nChoose category (1-{len(categories)}): ")
                    choice = int(choice) - 1
                    if 0 <= choice < len(categories):
                        selected_category = categories[choice]
                        break
                    else:
                        print(f"Please enter a number between 1 and {len(categories)}!")
                except ValueError:
                    print("Please enter a valid number!")
            
            print(f"\n🎯 Selected: {selected_category.upper()}")
            
            # Get 3 jokes from selected category
            for i in range(1, 4):
                print(f"\n--- {selected_category.title()} Joke {i}/3 ---")
                joke = api.get_joke_by_category(selected_category)
                rating = self.rate_joke(joke)
                
                if i < 3:
                    input("\nPress Enter for next joke...")
                    
        except Exception as e:
            print(f"❌ Error in category challenge: {e}")
        
        self.show_round_summary()

    def play_search_adventure(self):
        """Play search adventure mode."""
        print("\n🔍 SEARCH ADVENTURE MODE!")
        
        search_terms = ["code", "ninja", "computer", "epic", "power", "legend", "beard"]
        mystery_term = random.choice(search_terms)
        
        print(f"\n🎯 Mystery theme: '{mystery_term.upper()}'")
        print("Let's see what Chuck Norris jokes we can find!")
        
        try:
            results = api.search_jokes(mystery_term)
            
            if results['total'] == 0:
                print("😢 No jokes found! Let's try a random one instead.")
                joke = api.get_random_joke()
                self.rate_joke(joke)
            else:
                # Pick 3 random jokes from results
                available_jokes = results['result']
                num_jokes = min(3, len(available_jokes))
                selected_jokes = random.sample(available_jokes, num_jokes)
                
                for i, joke in enumerate(selected_jokes, 1):
                    print(f"\n--- Search Result {i}/{num_jokes} ---")
                    rating = self.rate_joke(joke)
                    
                    if i < num_jokes:
                        input("\nPress Enter for next joke...")
                        
        except Exception as e:
            print(f"❌ Error in search adventure: {e}")
        
        self.show_round_summary()

    def show_round_summary(self):
        """Show summary after a round."""
        print("\n" + "="*60)
        print("🏆 ROUND COMPLETE! 🏆")
        print(f"Final Score: {self.score} points")
        print(f"Jokes Rated: {len(self.jokes_seen)}")
        print(f"Favorites Saved: {len(self.favorite_jokes)}")
        
        if self.score >= 20:
            print("🌟 EXCELLENT! Chuck Norris is impressed!")
        elif self.score >= 15:
            print("👍 GREAT JOB! You know good humor!")
        elif self.score >= 10:
            print("😊 GOOD WORK! Keep rating jokes!")
        else:
            print("🎯 KEEP TRYING! More jokes await!")
        
        print("="*60)

    def show_favorites(self):
        """Display saved favorite jokes."""
        if not self.favorite_jokes:
            print("\n📭 No favorite jokes saved yet!")
            return
        
        print(f"\n⭐ YOUR FAVORITE JOKES ({len(self.favorite_jokes)}) ⭐")
        for i, joke in enumerate(self.favorite_jokes, 1):
            print(f"\n--- Favorite #{i} ---")
            print(utils.format_joke(joke))
    
    def save_favorites_to_file(self, filename="my_favorites.json"):
        """Save favorite jokes to a file."""
        if not self.favorite_jokes:
            print("📭 No favorites to save!")
            return
        
        try:
            import json
            from pathlib import Path
            
            file_path = Path(filename)
            with file_path.open('w', encoding='utf-8') as f:
                json.dump({
                    'score': self.score,
                    'total_jokes_rated': len(self.jokes_seen),
                    'favorites': self.favorite_jokes
                }, f, indent=2)
            
            print(f"💾 Saved {len(self.favorite_jokes)} favorite jokes to {file_path.absolute()}")
            
        except Exception as e:
            print(f"❌ Error saving favorites: {e}")

    def show_stats(self):
        """Show game statistics."""
        avg_score = self.score / len(self.jokes_seen) if self.jokes_seen else 0
        
        print(f"""
📊 GAME STATISTICS 📊
Total Score: {self.score} points
Jokes Rated: {len(self.jokes_seen)}
Average Rating: {avg_score:.1f} stars
Favorites Saved: {len(self.favorite_jokes)}
""")