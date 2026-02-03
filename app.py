import random
import sys

keep_playing = True

while keep_playing:
    print("Rock, Paper, or Scissors?")
    user_choice = input()
    computer_choice = random.randint(1, 3)
    print("")
    # 1 = Rock
    # 2 = Paper
    # 3 = Scissors
    if user_choice == "Rock":
        if computer_choice == 1:
            print("Rock. Tied!")
        elif computer_choice == 2:
            print("Paper. You Lose!")
        elif computer_choice == 3:
            print("Scissors. You Win!")

    elif user_choice == "Paper":
        if computer_choice == 1:
            print("Rock. You win!")
        elif computer_choice == 2:
            print("Paper. Tied!")
        elif computer_choice == 3:
            print("Scissors. You lose!")

    elif user_choice == "Scissors":
        if computer_choice == 1:
            print("Rock. You lose!")
        elif computer_choice == 2:
            print("Paper. You win!")
        elif computer_choice == 3:
            print("Scissors. Tied!")

    else:
        print(user_choice + ' is not a valid choice. Try again!')
    print("")
    print("Would you like to play again?")
    print("Y or N")
    want_to_keep_playing = input()
    if want_to_keep_playing == "Y":
        keep_playing = True
    elif want_to_keep_playing == "N":
        keep_playing = False

