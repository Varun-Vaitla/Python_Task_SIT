import random

user = input("Enter rock, paper or scissors: ").lower()

computer = random.choice(["rock", "paper", "scissors"])

print("Computer choice:", computer)

if user not in ["rock", "paper", "scissors"]:
    print("Invalid choice")

elif user == computer:
    print("Match Draw")

elif (user == "rock" and computer == "scissors") or \
     (user == "paper" and computer == "rock") or \
     (user == "scissors" and computer == "paper"):

    print("You Won!")

else:
    print("Computer Won!")