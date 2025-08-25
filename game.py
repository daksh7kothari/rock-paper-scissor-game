import random
scores = {"computer": 0}
def get_username():
    """Ask player name and return it."""
    while True:
        name = input("Enter your name: ").strip().lower()
        if name=="computer":
            print("\nKindly choose someother Name (not computer)")
        else:
            break
    if name not in scores:
        scores[name] = 0
    return name

def show_menu(name):
    """Display main menu."""
    print(f"\nHello {name}! Welcome to Rock-Paper-Scissors")
    print("1. Start game")
    print("2. Exit user")
    print("3. See leaderboard")
    print("4. Exit game")

def comp_choice():
    """Computer makes random choice."""
    return random.choice(["rock", "paper", "scissors"])

def user_choice():
    """Take user input."""
    return input("\n Enter your choice (rock/paper/scissors/exit): ").strip().lower()

def play_round(player, computer, name):
    """Decide winner of one round."""
    if player == "exit":
        return False
    
    if player not in ["rock", "paper", "scissors"]:
        print("Invalid choice, try again.")
        return True
    
    if player == computer:
        print(f"Your choice: {player} | Computer Choice: {computer}")
        print(f"Both chose {player}. It's a draw!")
        scores[name] += 1
        scores["computer"] += 1
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
       
       print(f"Your choice: {player} | Computer Choice: {computer}")
       print(f"You win! {player} beats {computer}")
       scores[name] += 1
    else:
        print(f"Your choice: {player} | Computer Choice: {computer}")
        print(f"Computer wins! {computer} beats {player}")
        scores["computer"] += 1
    
    return True 

def main():
    while True:
        name = get_username()
        
        while True:
            show_menu(name)
            try:
                option = int(input("Enter your choice (1/2/3/4): "))
            except ValueError:
                print("Please enter a number.")
                continue

            if option == 1:
                while True:
                    player = user_choice()
                    computer = comp_choice()
                    if not play_round(player, computer, name):
                        print(f"\nWe wish to see you again {name}, Exiting game round...")
                        break

            elif option == 2:
                print(f"Goodbye {name}, returning to main menu.")
                break

            elif option == 3:
                print("\nLeaderboard:")
                for player, score in scores.items():
                    print(f"{player}: {score}")

            elif option == 4:
                print("Thanks for playing!")
                return
            else:
                print("Invalid option. Choose 1-4.")

# Run the game
main()
