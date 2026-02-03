import random

keep_playing = True
player_score = 0
computer_score = 0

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
            print("Current score")
            print("You: ", player_score)
            print("Computer: ", computer_score)
        elif computer_choice == 2:
            print("Paper. You Lose!")
            computer_score += 1
            print("Current score")
            print("You: ", player_score)
            print("Computer: ", computer_score)
        elif computer_choice == 3:
            print("Scissors. You Win!")
            player_score += 1
            print("Current score")
            print("You: ", player_score)
            print("Computer: ", computer_score)

    elif user_choice == "Paper":
        if computer_choice == 1:
            print("Rock. You win!")
            player_score += 1
            print("Current score")
            print("You: ", player_score)
            print("Computer: ", computer_score)
        elif computer_choice == 2:
            print("Paper. Tied!")
            print("Current score")
            print("You: ", player_score)
            print("Computer: ", computer_score)
        elif computer_choice == 3:
            print("Scissors. You lose!")
            computer_score += 1
            print("Current score")
            print("You: ", player_score)
            print("Computer: ", computer_score)

    elif user_choice == "Scissors":
        if computer_choice == 1:
            print("Rock. You lose!")
            computer_score += 1
            print("Current score")
            print("You: ", player_score)
            print("Computer: ", computer_score)
        elif computer_choice == 2:
            print("Paper. You win!")
            player_score += 1
            print("Current score")
            print("You: ", player_score)
            print("Computer: ", computer_score)
        elif computer_choice == 3:
            print("Scissors. Tied!")
            print("Current score")
            print("You: ", player_score)
            print("Computer: ", computer_score)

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

