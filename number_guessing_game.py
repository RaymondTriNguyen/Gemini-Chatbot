import random
import time
import os

class NumberGuessingGame:
    def __init__(self):
        self.score = 0
        self.games_played = 0
        self.high_score = 0
        
    def clear_screen(self):
        """Clear the console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """Print the game header"""
        print("=" * 60)
        print("🎯  NUMBER GUESSING GAME  🎯")
        print("=" * 60)
        print(f"🏆 High Score: {self.high_score} | 🎮 Games Played: {self.games_played}")
        print(f"⭐ Current Score: {self.score}")
        print("=" * 60)
    
    def get_difficulty(self):
        """Let player choose difficulty level"""
        print("\n📊 Choose Difficulty Level:")
        print("1. 🟢 Easy (1-50, 12 attempts)")
        print("2. 🟡 Medium (1-100, 10 attempts)")
        print("3. 🔴 Hard (1-200, 8 attempts)")
        print("4. 💀 Expert (1-500, 6 attempts)")
        
        while True:
            try:
                choice = input("\nEnter your choice (1-4): ").strip()
                if choice in ['1', '2', '3', '4']:
                    difficulties = {
                        '1': (50, 12, "Easy"),
                        '2': (100, 10, "Medium"),
                        '3': (200, 8, "Hard"),
                        '4': (500, 6, "Expert")
                    }
                    max_num, attempts, name = difficulties[choice]
                    print(f"\n🎯 Selected: {name} Mode")
                    return max_num, attempts, name
                else:
                    print("❌ Please enter a number between 1 and 4!")
            except ValueError:
                print("❌ Invalid input! Please try again.")
    
    def play_game(self, max_number, max_attempts, difficulty_name):
        """Play one round of the game"""
        target = random.randint(1, max_number)
        attempts_used = 0
        
        print(f"\n🎲 I'm thinking of a number between 1 and {max_number}")
        print(f"💡 You have {max_attempts} attempts to guess it!")
        print("=" * 40)
        
        while attempts_used < max_attempts:
            attempts_left = max_attempts - attempts_used
            print(f"\n🔄 Attempts left: {attempts_left}")
            
            try:
                guess = input("🔢 Enter your guess: ").strip()
                
                if not guess:
                    print("❌ Please enter a number!")
                    continue
                
                guess = int(guess)
                
                if guess < 1 or guess > max_number:
                    print(f"❌ Please enter a number between 1 and {max_number}!")
                    continue
                
                attempts_used += 1
                
                if guess == target:
                    self.handle_win(attempts_used, max_attempts, difficulty_name, target)
                    return True
                elif guess < target:
                    print("📈 Too low! Try a higher number.")
                    if attempts_left > 1:
                        print("💡 Hint: The number is higher than", guess)
                else:
                    print("📉 Too high! Try a lower number.")
                    if attempts_left > 1:
                        print("💡 Hint: The number is lower than", guess)
                
                # Visual progress indicator
                progress = "🟢" * (max_attempts - attempts_used) + "🔴" * attempts_used
                print(f"Progress: {progress}")
                
            except ValueError:
                print("❌ Please enter a valid number!")
                continue
        
        # Player ran out of attempts
        self.handle_loss(target)
        return False
    
    def handle_win(self, attempts_used, max_attempts, difficulty_name, target):
        """Handle when player wins"""
        attempts_left = max_attempts - attempts_used
        base_score = 100
        
        # Bonus points for unused attempts
        bonus = attempts_left * 20
        
        # Difficulty multiplier
        difficulty_multipliers = {
            "Easy": 1,
            "Medium": 1.5,
            "Hard": 2,
            "Expert": 3
        }
        
        multiplier = difficulty_multipliers.get(difficulty_name, 1)
        round_score = int((base_score + bonus) * multiplier)
        
        self.score += round_score
        
        print("\n" + "🎉" * 20)
        print("🎉 CONGRATULATIONS! YOU WON! 🎉")
        print("🎉" * 20)
        print(f"🎯 The number was: {target}")
        print(f"⭐ Round Score: {round_score}")
        print(f"🏆 Total Score: {self.score}")
        print(f"🎮 Attempts used: {attempts_used}/{max_attempts}")
        
        if round_score > self.high_score:
            self.high_score = round_score
            print("🏆 NEW HIGH SCORE! 🏆")
        
        time.sleep(2)
    
    def handle_loss(self, target):
        """Handle when player loses"""
        print("\n" + "💀" * 20)
        print("💀 GAME OVER! 💀")
        print("💀" * 20)
        print(f"🎯 The number was: {target}")
        print("😔 Better luck next time!")
        time.sleep(2)
    
    def show_stats(self):
        """Display game statistics"""
        self.clear_screen()
        self.print_header()
        
        if self.games_played > 0:
            avg_score = self.score / self.games_played
            print(f"\n📊 GAME STATISTICS:")
            print(f"🎮 Total Games: {self.games_played}")
            print(f"⭐ Total Score: {self.score}")
            print(f"🏆 High Score: {self.high_score}")
            print(f"📈 Average Score: {avg_score:.1f}")
        else:
            print("\n📊 No games played yet!")
        
        input("\nPress Enter to continue...")
    
    def run(self):
        """Main game loop"""
        while True:
            self.clear_screen()
            self.print_header()
            
            print("\n🎮 What would you like to do?")
            print("1. 🎯 Play Game")
            print("2. 📊 View Statistics")
            print("3. 🚪 Quit")
            
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice == '1':
                self.games_played += 1
                max_num, attempts, difficulty = self.get_difficulty()
                self.play_game(max_num, attempts, difficulty)
                
                # Ask if player wants to play again
                play_again = input("\n🎮 Play another round? (y/n): ").strip().lower()
                if play_again not in ['y', 'yes']:
                    print("\n👋 Thanks for playing! Goodbye!")
                    break
                    
            elif choice == '2':
                self.show_stats()
                
            elif choice == '3':
                print("\n👋 Thanks for playing! Final Score:", self.score)
                break
                
            else:
                print("❌ Invalid choice! Please enter 1, 2, or 3.")
                time.sleep(1)

def main():
    """Main function to start the game"""
    print("🎮 Starting Number Guessing Game...")
    time.sleep(1)
    
    game = NumberGuessingGame()
    game.run()

if __name__ == "__main__":
    main()
