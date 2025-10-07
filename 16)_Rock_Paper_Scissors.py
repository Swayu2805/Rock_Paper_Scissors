import random

exit = False
user_points = 0
computer_points = 0  

while exit == False:

    options = ["Rock", "Paper", "Scissors"]
    user_input = input("Choose Rock, Paper, Scissors or Exit: ")
    computer_input = random.choice(options)
    
    if user_input == "Exit":
        print("\nGame Over!")
        print(f"Final Score -> You: {user_points} | Computer: {computer_points}")
        break

    if user_input == "Rock":
        if computer_input == "Rock":
            print("Your Input is Rock")
            print("Computer Input is Rock")
            print("It is a Tie!")
        elif computer_input == "Paper":
            print("Your Input is Rock")
            print("Computer Input is Paper")
            print("Computer Wins")
            computer_points += 1
        elif computer_input == "Scissors":
            print("Your Input is Rock")
            print("Computer Input is Scissors")
            print("You Win")
            user_points += 1

    elif user_input == "Paper":
        if computer_input == "Rock":
            print("Your Input is Paper")
            print("Computer Input is Rock")
            print("You Win")
            user_points += 1
        elif computer_input == "Paper":
            print("Your Input is Paper")
            print("Computer Input is Paper")
            print("It is a Tie!")
        elif computer_input == "Scissors":
            print("Your Input is Paper")
            print("Computer Input is Scissors")
            print("Computer Wins")
            computer_points += 1

    elif user_input == "Scissors":
        if computer_input == "Rock":
            print("Your Input is Scissors")
            print("Computer Input is Rock")
            print("Computer Wins")
            computer_points += 1
        elif computer_input == "Paper":
            print("Your Input is Scissors")
            print("Computer Input is Paper")
            print("You Win")
            user_points += 1
        elif computer_input == "Scissors":
            print("Your Input is Scissors")
            print("Computer Input is Scissors")
            print("It is a Tie!")

    else:
        print("Invalid Input")

    print(f"Score -> You: {user_points} | Computer: {computer_points}\n")
