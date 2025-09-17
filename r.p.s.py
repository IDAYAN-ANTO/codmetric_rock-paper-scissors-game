import random

def get_user_choice(valid_moves):
    """Get and validate user input"""
    while True:
        choice = input("Enter your move (rock, paper, scissors) or 'exit' to quit: ").lower()
        if choice == "exit":
            return None
        if choice in valid_moves:
            return choice
        print("⚠️ Invalid input. Please choose rock, paper, or scissors.")

def determine_winner(user, computer):
    """Determine round winner"""
    if user == computer:
        return "tie"
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        return "user"
    else:
        return "computer"

def display_scoreboard(score):
    """Display current scores"""
    print("\n📊 Scoreboard:")
    print(f"🙂 You: {score['user']} | 💻 Computer: {score['computer']} | 🤝 Ties: {score['tie']}")

def play_rps():
    valid_moves = {"rock", "paper", "scissors"}
    score = {"user": 0, "computer": 0, "tie": 0}

    print("🎮 Welcome to Rock-Paper-Scissors Advanced Edition!")
    print("Type 'exit' anytime to quit.\n")

    # Choose play mode
    mode = input("Do you want to play infinite mode or best of N rounds? (infinite/best): ").lower()
    best_of = None
    if mode == "best":
        while True:
            try:
                best_of = int(input("Enter N (must be odd, e.g., 3, 5, 7): "))
                if best_of % 2 == 1 and best_of > 0:
                    break
                else:
                    print("⚠️ Please enter a positive odd number.")
            except ValueError:
                print("⚠️ Invalid input. Enter a number.")

    rounds_played = 0
    while True:
        user_choice = get_user_choice(valid_moves)
        if user_choice is None:  # exit option
            print("👋 Thanks for playing! Final results below.")
            break

        computer_choice = random.choice(list(valid_moves))
        print(f"💻 Computer chose: {computer_choice}")

        winner = determine_winner(user_choice, computer_choice)
        if winner == "user":
            print("🎉 You win this round!")
            score["user"] += 1
        elif winner == "computer":
            print("😢 Computer wins this round!")
            score["computer"] += 1
        else:
            print("🤝 It's a tie!")
            score["tie"] += 1

        rounds_played += 1
        display_scoreboard(score)

        # If playing "best of N", check win condition
        if best_of:
            needed_wins = (best_of // 2) + 1
            if score["user"] >= needed_wins:
                print("\n🏆 Congratulations! You won the series!")
                break
            elif score["computer"] >= needed_wins:
                print("\n💻 Computer wins the series! Better luck next time.")
                break
            elif rounds_played == best_of:
                print("\n⚖️ Series ended in a tie!")
                break

        # Ask to continue in infinite mode
        if not best_of:
            again = input("\nPlay another round? (yes/no): ").lower()
            if again != "yes":
                print("👋 Game over. Thanks for playing!")
                break

    # Final scoreboard
    print("\n=== 🏁 Final Scoreboard ===")
    display_scoreboard(score)

# Run the advanced game
play_rps()
