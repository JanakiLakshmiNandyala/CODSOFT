import random

def play_game():
    print("--- Rock-Paper-Scissors Game ---")
    print("Rules: Rock beats Scissors | Scissors beat Paper | Paper beats Rock\n")

    choices = ["rock", "paper", "scissors"]
    user_score = 0
    computer_score = 0

    while True:
        user_choice = input("Choose rock, paper, or scissors: ").lower().strip()
        
        if user_choice not in choices:
            print("Invalid choice! Please type 'rock', 'paper', or 'scissors'.\n")
            continue

        computer_choice = random.choice(choices)
        print(f"\nYou chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        if user_choice == computer_choice:
            print("Result: It's a tie!")
        elif (
            (user_choice == "rock" and computer_choice == "scissors") or
            (user_choice == "scissors" and computer_choice == "paper") or
            (user_choice == "paper" and computer_choice == "rock")
        ):
            print("Result: You win this round!")
            user_score += 1
        else:
            print("Result: You lose this round!")
            computer_score += 1

        print(f"Score -> You: {user_score} | Computer: {computer_score}\n")

        play_again = input("Do you want to play another round? (yes/no): ").lower().strip()
        if play_again not in ("yes", "y"):
            print("\nThanks for playing! Final Score:")
            print(f"You: {user_score} | Computer: {computer_score}")
            break
        print("-" * 35)

if __name__ == "__main__":
    play_game()
