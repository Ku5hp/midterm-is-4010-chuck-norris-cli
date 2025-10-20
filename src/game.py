"""Game functionality for Chuck Norris CLI."""

import random
import time
import operator
from . import api
from . import utils

class ChuckNorrisGame:
    """A math + Chuck Norris joke game where you solve problems to earn jokes."""
    
    def __init__(self):
        self.score = 0
        self.correct_answers = 0
        self.total_questions = 0
        self.jokes_earned = []
        self.operations = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '//': operator.floordiv
        }
        
    def display_welcome(self):
        """Display welcome message."""
        print("""
Welcome to the Math + Chuck Norris Joke game!
Type 'q' or 'quit' to exit at any prompt.

🤠 How it works:
- Solve math problems correctly to earn Chuck Norris jokes
- Get addition, subtraction, multiplication, and division questions
- Each correct answer earns you a hilarious joke!
- Track your accuracy and joke collection

Let's test your math skills and reward you with Chuck Norris wisdom!
""")

    def generate_math_question(self):
        """Generate a random math question."""
        operation = random.choice(list(self.operations.keys()))
        
        if operation == '+':
            # Addition: numbers 1-50
            num1 = random.randint(1, 50)
            num2 = random.randint(1, 50)
        elif operation == '-':
            # Subtraction: ensure positive result
            num1 = random.randint(10, 50)
            num2 = random.randint(1, num1)
        elif operation == '*':
            # Multiplication: smaller numbers
            num1 = random.randint(2, 12)
            num2 = random.randint(2, 12)
        else:  # division
            # Division: ensure whole number result
            num2 = random.randint(2, 12)
            result = random.randint(2, 20)
            num1 = num2 * result
            
        correct_answer = self.operations[operation](num1, num2)
        question = f"{num1} {operation} {num2}"
        
        return question, correct_answer
    
    def ask_math_question(self):
        """Ask a math question and return if answer is correct."""
        question, correct_answer = self.generate_math_question()
        self.total_questions += 1
        
        while True:
            user_input = input(f"What is {question}?\nYour answer: ").strip()
            
            # Check for quit
            if user_input.lower() in ['q', 'quit']:
                return 'quit'
            
            try:
                user_answer = int(user_input)
                if user_answer == correct_answer:
                    print("🎉 Correct! Here's your Chuck Norris joke reward:")
                    self.correct_answers += 1
                    return True
                else:
                    print(f"❌ Wrong! The correct answer was {correct_answer}")
                    print("No joke this time, but keep trying!")
                    return False
            except ValueError:
                print("Please enter a valid number or 'q' to quit!")
    
    def show_joke_reward(self):
        """Show a Chuck Norris joke as reward for correct answer."""
        try:
            joke = api.get_random_joke()
            print("\n" + "="*60)
            print(utils.format_joke(joke))
            print("="*60)
            self.jokes_earned.append(joke)
            self.score += 10  # 10 points per correct answer
        except Exception as e:
            print(f"😅 Couldn't fetch your joke reward: {e}")
            print("But Chuck Norris is still proud of your math skills!")

    def play_math_game(self, num_questions=5):
        """Play the main math + jokes game."""
        print(f"\n🧮 Let's solve {num_questions} math problems!")
        print("Solve correctly to earn Chuck Norris jokes!\n")
        
        for i in range(1, num_questions + 1):
            print(f"--- Question {i}/{num_questions} ---")
            
            result = self.ask_math_question()
            
            if result == 'quit':
                print("\n👋 Thanks for playing! Chuck Norris respects quitters... NOT! 😄")
                break
            elif result:  # Correct answer
                self.show_joke_reward()
                print(f"\n🏆 Score: {self.score} points | Correct: {self.correct_answers}/{self.total_questions}")
            else:  # Wrong answer
                print(f"🏆 Score: {self.score} points | Correct: {self.correct_answers}/{self.total_questions}")
            
            if i < num_questions and result != 'quit':
                input("\nPress Enter for next question...")
        
        if result != 'quit':
            self.show_game_summary()



    def show_game_summary(self):
        """Show summary after the game."""
        print("\n" + "="*60)
        print("🏆 GAME COMPLETE! 🏆")
        print(f"Final Score: {self.score} points")
        print(f"Questions Answered: {self.total_questions}")
        print(f"Correct Answers: {self.correct_answers}")
        
        if self.total_questions > 0:
            accuracy = (self.correct_answers / self.total_questions) * 100
            print(f"Accuracy: {accuracy:.1f}%")
            print(f"Jokes Earned: {len(self.jokes_earned)}")
            
            if accuracy >= 80:
                print("🌟 EXCELLENT! Chuck Norris approves of your math skills!")
            elif accuracy >= 60:
                print("👍 GOOD JOB! Chuck Norris thinks you're decent at math!")
            elif accuracy >= 40:
                print("😊 NOT BAD! Even Chuck Norris had to learn math once!")
            else:
                print("🎯 KEEP PRACTICING! Chuck Norris believes in you!")
        
        print("="*60)

    def show_earned_jokes(self):
        """Display jokes earned through correct answers."""
        if not self.jokes_earned:
            print("\n📭 No jokes earned yet! Solve math problems to earn jokes!")
            return
        
        print(f"\n🏆 YOUR EARNED JOKES ({len(self.jokes_earned)}) 🏆")
        for i, joke in enumerate(self.jokes_earned, 1):
            print(f"\n--- Earned Joke #{i} ---")
            print(utils.format_joke(joke))
    
    def save_earned_jokes_to_file(self, filename="earned_jokes.json"):
        """Save earned jokes to a file."""
        if not self.jokes_earned:
            print("📭 No earned jokes to save!")
            return
        
        try:
            import json
            from pathlib import Path
            
            file_path = Path(filename)
            accuracy = (self.correct_answers / self.total_questions * 100) if self.total_questions > 0 else 0
            
            with file_path.open('w', encoding='utf-8') as f:
                json.dump({
                    'score': self.score,
                    'total_questions': self.total_questions,
                    'correct_answers': self.correct_answers,
                    'accuracy': accuracy,
                    'earned_jokes': self.jokes_earned
                }, f, indent=2)
            
            print(f"💾 Saved {len(self.jokes_earned)} earned jokes to {file_path.absolute()}")
            
        except Exception as e:
            print(f"❌ Error saving jokes: {e}")

    def show_stats(self):
        """Show game statistics."""
        accuracy = (self.correct_answers / self.total_questions * 100) if self.total_questions > 0 else 0
        
        print(f"""
📊 MATH GAME STATISTICS 📊
Total Score: {self.score} points
Questions Answered: {self.total_questions}
Correct Answers: {self.correct_answers}
Accuracy: {accuracy:.1f}%
Jokes Earned: {len(self.jokes_earned)}
""")