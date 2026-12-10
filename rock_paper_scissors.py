
import random

choices = ["rock", "paper", "scissors"]

player_score = 0
computer_score = 0

print("ROCK PAPER SCISSORS GAME")

for i in range(5):
    player = input("Choose rock, paper or scissors: ").lower()

    if player not in choices:
        print("Invalid input! Try again.")
        continue

    computer = random.choice(choices)
    print("Computer chose:", computer)

    if player == computer:
        print("It's a tie!")
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        print("You win this round!")
        player_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

print("Your Score:", player_score)
print("Computer Score:", computer_score)

if player_score > computer_score:
    print("Congratulations! You won!")
elif computer_score > player_score:
    print("Computer won!")
else:
    print("Match Draw!")
