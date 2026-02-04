import random

keep_playing = True
player_score = 0
computer_score = 0


def print_score():
    print("Current score")
    print("You: ", player_score)
    print("Computer: ", computer_score)


while keep_playing:
    print("Rock, Paper, or Scissors?")
    user_choice = input()
    computer_choice = random.randint(1, 3)
    print("")
    # 1 = Rock
    # 2 = Paper
    # 3 = Scissors

    match user_choice:
        case "Rock":
            if computer_choice == 1:
                print("Rock. Tied!")
                print_score()
            elif computer_choice == 2:
                print("Paper. You Lose!")
                computer_score += 1
                print_score()
            elif computer_choice == 3:
                print("Scissors. You Win!")
                player_score += 1
                print_score()

        case "Paper":
            if computer_choice == 1:
                print("Rock. You win!")
                player_score += 1
                print_score()
            elif computer_choice == 2:
                print("Paper. Tied!")
                print_score()
            elif computer_choice == 3:
                print("Scissors. You lose!")
                computer_score += 1
                print_score()

        case "Scissors":
            if computer_choice == 1:
                print("Rock. You lose!")
                computer_score += 1
                print_score()
            elif computer_choice == 2:
                print("Paper. You win!")
                player_score += 1
                print_score()
            elif computer_choice == 3:
                print("Scissors. Tied!")
                print_score()

    # Code above was able to be refactored into the following with chat bots help.
    # Need to read the refactor and if understood, implement here.
    # match user_choice:
    #     case "Rock" | "Paper" | "Scissors":
    #         names = {1: "Rock", 2: "Paper", 3: "Scissors"}
    #         beats = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}
    #         computer_name = names[computer_choice]
    #         print(f"{computer_name}. ", end="")
    #         if computer_name == user_choice:
    #             print("Tied!")
    #         elif beats[user_choice] == computer_name:
    #             print("You Win!")
    #             player_score += 1
    #         else:
    #             print("You Lose!")
    #             computer_score += 1
    #         print_score()

        case _:
            print(user_choice + ' is not a valid choice. Try again!')
    print("")
    print("Would you like to play again?")
    print("Y or N")
    want_to_keep_playing = input()
    if want_to_keep_playing == "Y":
        keep_playing = True
    elif want_to_keep_playing == "N":
        keep_playing = False
