import random

user_score = 0
computer_score = 0

while True:
    print("\n----- Rock Paper Scissor Game -----")
    print("Choose:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissor")

    user = input("Enter your choice (rock/paper/scissor): ").lower()

    if user not in ["rock", "paper", "scissor"]:
        print("Invalid Choice! Please try again.")
        continue

    choices = ["rock", "paper", "scissor"]
    computer = random.choice(choices)

    print("\nYou chose:", user)
    print("Computer chose:", computer)

    if user == computer:
        print("It's a Tie!")

    elif (user == "rock" and computer == "scissor") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissor" and computer == "paper"):
        print("Congratulations! You Win!")
        user_score += 1

    else:
        print("Computer Wins!")
        computer_score += 1

    print("\nScore")
    print("Your Score:", user_score)
    print("Computer Score:", computer_score)

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("\nFinal Score")
        print("Your Score:", user_score)
        print("Computer Score:", computer_score)
        print("Thank you for playing!")
        break