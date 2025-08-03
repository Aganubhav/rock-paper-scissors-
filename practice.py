import random

choices = ["rock", "paper", "scissors"]

playerchoice = input("Enter rock, paper, or scissors: ").lower()

if playerchoice not in choices:
    print("Invalid choice.")
else:
    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")

    if playerchoice == computer_choice:
        print("It's a tie!")
    elif (
        (playerchoice == "rock" and computer_choice == "scissors") or
        (playerchoice == "paper" and computer_choice == "rock") or
        (playerchoice == "scissors" and computer_choice == "paper")
    ):
        print("You win!")
    else:
        print("You lose!")
