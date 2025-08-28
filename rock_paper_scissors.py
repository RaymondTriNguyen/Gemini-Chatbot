import random
import time
import os

class RockPaperScissors:
    def __init__(self):
        self.player_score = 0
        self.computer_score = 0
        self.games_played = 0
        self.win_streak = 0
        self.longest_streak = 0
        
    def clear_screen(self):
        """Clear the console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """Print the game header"""
        print("=" * 60)
        print("🪨  ROCK, PAPER, SCISSORS  ✂️")
        print("=" * 60)
        print(f"🎮 Games Played: {self.games_played}")
        print(f"🏆 Player Score: {self.player_score} | 🤖 Computer Score: {self.computer_score}")
        print(f"🔥 Win Streak: {self.win_streak} | 🏅 Longest Streak: {self.longest_streak}")
        print("=" * 60)
    
    def get_player_choice(self):
        """Get player's choice with input validation"""
        print("\n🎯 Make your choice:")
        print("1. 🪨 Rock")
        print("2. 📄 Paper") 
        print("3. ✂️ Scissors")
        print("4. 🚪 Quit to main menu")
        
        while True:
            try:
                choice = input("\nEnter your choice (1-4): ").strip()
                if choice in ['1', '2', '3', '4']:
                    choices = {
                        '1': "Rock",
                        '2': "Paper", 
                        '3': "Scissors",
                        '4': "Quit"
                    }
                    return choices[choice]
                else:
                    print("❌ Please enter a number between 1 and 4!")
            except ValueError:
                print("❌ Invalid input! Please try again.")
    
    def get_computer_choice(self, difficulty="normal"):
        """Get computer's choice based on difficulty"""
        if difficulty == "easy":
            # Easy mode: computer makes random choices
            return random.choice(["Rock", "Paper", "Scissors"])
        elif difficulty == "hard":
            # Hard mode: computer tries to counter player's patterns
            if self.games_played > 3:
                # Analyze last few moves and counter
                return self.smart_computer_choice()
            else:
                return random.choice(["Rock", "Paper", "Scissors"])
        else:
            # Normal mode: slight bias towards rock
            weights = [0.4, 0.3, 0.3]  # Rock, Paper, Scissors
            return random.choices(["Rock", "Paper", "Scissors"], weights=weights)[0]
    
    def smart_computer_choice(self):
        """Smart computer choice based on player patterns"""
        # This is a simplified version - in a real game you'd track more history
        if self.win_streak > 2:
            # If player is winning a lot, be more aggressive
            return random.choice(["Rock", "Rock", "Paper", "Scissors"])
        else:
            # Normal random choice
            return random.choice(["Rock", "Paper", "Scissors"])
    
    def determine_winner(self, player_choice, computer_choice):
        """Determine the winner of the round"""
        if player_choice == computer_choice:
            return "tie"
        
        winning_combinations = {
            "Rock": "Scissors",
            "Paper": "Rock", 
            "Scissors": "Paper"
        }
        
        if winning_combinations[player_choice] == computer_choice:
            return "player"
        else:
            return "computer"
    
    def get_choice_emoji(self, choice):
        """Get emoji for each choice"""
        emojis = {
            "Rock": "🪨",
            "Paper": "📄",
            "Scissors": "✂️"
        }
        return emojis.get(choice, "❓")
    
    def display_round_result(self, player_choice, computer_choice, result):
        """Display the result of the round"""
        print("\n" + "🎲" * 20)
        print("🎲 ROUND RESULT 🎲")
        print("🎲" * 20)
        
        print(f"\n👤 You chose: {self.get_choice_emoji(player_choice)} {player_choice}")
        print(f"🤖 Computer chose: {self.get_choice_emoji(computer_choice)} {computer_choice}")
        
        if result == "tie":
            print("\n🤝 It's a TIE! No points awarded.")
            self.win_streak = 0
        elif result == "player":
            print("\n🎉 YOU WIN! 🎉")
            print("⭐ +1 point to you!")
            self.player_score += 1
            self.win_streak += 1
            if self.win_streak > self.longest_streak:
                self.longest_streak = self.win_streak
                print("🔥 NEW WIN STREAK RECORD! 🔥")
        else:
            print("\n💀 Computer wins! 💀")
            print("😔 +1 point to computer")
            self.computer_score += 1
            self.win_streak = 0
        
        print(f"\n📊 Current Score: You {self.player_score} - {self.computer_score} Computer")
        print(f"🔥 Win Streak: {self.win_streak}")
        
        time.sleep(2)
    
    def get_difficulty(self):
        """Let player choose difficulty level"""
        print("\n📊 Choose Difficulty Level:")
        print("1. 🟢 Easy (Random computer)")
        print("2. 🟡 Normal (Slight rock bias)")
        print("3. 🔴 Hard (Smart computer)")
        
        while True:
            try:
                choice = input("\nEnter your choice (1-3): ").strip()
                if choice in ['1', '2', '3']:
                    difficulties = {
                        '1': "easy",
                        '2': "normal",
                        '3': "hard"
                    }
                    difficulty = difficulties[choice]
                    print(f"\n🎯 Selected: {difficulty.title()} Mode")
                    return difficulty
                else:
                    print("❌ Please enter a number between 1 and 3!")
            except ValueError:
                print("❌ Invalid input! Please try again.")
    
    def play_round(self, difficulty="normal"):
        """Play one round of the game"""
        player_choice = self.get_player_choice()
        
        if player_choice == "Quit":
            return False
        
        computer_choice = self.get_computer_choice(difficulty)
        result = self.determine_winner(player_choice, computer_choice)
        
        self.display_round_result(player_choice, computer_choice, result)
        self.games_played += 1
        
        return True
    
    def play_best_of(self, rounds, difficulty="normal"):
        """Play best of N rounds"""
        print(f"\n🏆 BEST OF {rounds} ROUNDS!")
        print(f"🎯 First to win {(rounds // 2) + 1} rounds wins the match!")
        print("=" * 40)
        
        player_wins = 0
        computer_wins = 0
        
        while player_wins < (rounds // 2) + 1 and computer_wins < (rounds // 2) + 1:
            print(f"\n📊 Match Score: You {player_wins} - {computer_wins} Computer")
            print(f"🎯 First to {(rounds // 2) + 1} wins!")
            
            player_choice = self.get_player_choice()
            if player_choice == "Quit":
                return False
            
            computer_choice = self.get_computer_choice(difficulty)
            result = self.determine_winner(player_choice, computer_choice)
            
            if result == "player":
                player_wins += 1
            elif result == "computer":
                computer_wins += 1
            
            self.display_round_result(player_choice, computer_choice, result)
            self.games_played += 1
        
        # Display match winner
        print("\n" + "🏆" * 20)
        if player_wins > computer_wins:
            print("🏆 CONGRATULATIONS! YOU WON THE MATCH! 🏆")
        else:
            print("💀 Computer won the match! Better luck next time!")
        print("🏆" * 20)
        
        time.sleep(3)
        return True
    
    def show_stats(self):
        """Display game statistics"""
        self.clear_screen()
        self.print_header()
        
        if self.games_played > 0:
            win_rate = (self.player_score / self.games_played) * 100
            print(f"\n📊 GAME STATISTICS:")
            print(f"🎮 Total Games: {self.games_played}")
            print(f"🏆 Player Wins: {self.player_score}")
            print(f"🤖 Computer Wins: {self.computer_score}")
            print(f"🤝 Ties: {self.games_played - self.player_score - self.computer_score}")
            print(f"📈 Win Rate: {win_rate:.1f}%")
            print(f"🔥 Current Win Streak: {self.win_streak}")
            print(f"🏅 Longest Win Streak: {self.longest_streak}")
            
            if self.player_score > self.computer_score:
                print(f"🎯 Overall Winner: YOU! 🎉")
            elif self.computer_score > self.player_score:
                print(f"🎯 Overall Winner: Computer 💀")
            else:
                print(f"🎯 Overall Result: TIE! 🤝")
        else:
            print("\n📊 No games played yet!")
        
        input("\nPress Enter to continue...")
    
    def show_rules(self):
        """Display game rules"""
        self.clear_screen()
        print("📖 ROCK, PAPER, SCISSORS RULES")
        print("=" * 40)
        print("\n🎯 How to Play:")
        print("• Rock (🪨) beats Scissors (✂️)")
        print("• Paper (📄) beats Rock (🪨)")
        print("• Scissors (✂️) beats Paper (📄)")
        print("• Same choices result in a tie")
        
        print("\n🏆 Scoring:")
        print("• Win: +1 point")
        print("• Loss: +1 point to computer")
        print("• Tie: No points awarded")
        
        print("\n🎮 Game Modes:")
        print("• Single Round: Play one round")
        print("• Best of 3: First to win 2 rounds")
        print("• Best of 5: First to win 3 rounds")
        print("• Best of 7: First to win 4 rounds")
        
        print("\n📊 Difficulty Levels:")
        print("• Easy: Computer makes random choices")
        print("• Normal: Computer has slight rock bias")
        print("• Hard: Computer tries to counter patterns")
        
        input("\nPress Enter to continue...")
    
    def run(self):
        """Main game loop"""
        while True:
            self.clear_screen()
            self.print_header()
            
            print("\n🎮 What would you like to do?")
            print("1. 🎯 Single Round")
            print("2. 🏆 Best of 3")
            print("3. 🏆 Best of 5")
            print("4. 🏆 Best of 7")
            print("5. 📊 View Statistics")
            print("6. 📖 View Rules")
            print("7. 🚪 Quit")
            
            choice = input("\nEnter your choice (1-7): ").strip()
            
            if choice == '1':
                difficulty = self.get_difficulty()
                self.play_round(difficulty)
                
            elif choice == '2':
                difficulty = self.get_difficulty()
                self.play_best_of(3, difficulty)
                
            elif choice == '3':
                difficulty = self.get_difficulty()
                self.play_best_of(5, difficulty)
                
            elif choice == '4':
                difficulty = self.get_difficulty()
                self.play_best_of(7, difficulty)
                
            elif choice == '5':
                self.show_stats()
                
            elif choice == '6':
                self.show_rules()
                
            elif choice == '7':
                print("\n👋 Thanks for playing! Final Score:")
                print(f"👤 You: {self.player_score} | 🤖 Computer: {self.computer_score}")
                if self.player_score > self.computer_score:
                    print("🎉 You won overall! 🎉")
                elif self.computer_score > self.player_score:
                    print("💀 Computer won overall! 💀")
                else:
                    print("🤝 It's a tie overall! 🤝")
                break
                
            else:
                print("❌ Invalid choice! Please enter 1-7.")
                time.sleep(1)

def main():
    """Main function to start the game"""
    print("🎮 Starting Rock, Paper, Scissors...")
    time.sleep(1)
    
    game = RockPaperScissors()
    game.run()

if __name__ == "__main__":
    main()
