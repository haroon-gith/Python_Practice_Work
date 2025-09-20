import random

l = ['Rock', 'Paper', 'Scissor']

while True:
    Ucount = 0
    Ccount = 0
    Uchoice = int(input("""
Welcome to the game....
         1. Start the game!
         2. Exit the game! 
"""))
    if Uchoice == 1:
        for a in range(1, 4): 
            Cchoice = random.choice(l)  # Must be chosen each round

            Uinput = int(input('''
Please select one.....                          
            1. Rock
            2. Paper
            3. Scissor
'''))
            if Uinput == 1:
                uselect = 'Rock'
            elif Uinput == 2:
                uselect = 'Paper'
            elif Uinput == 3:
                uselect = 'Scissor'
            else:
                print("Invalid input, skipping round.")
                continue

            print(f"Computer selected: {Cchoice}")
            print(f"You selected: {uselect}")

            if Cchoice == uselect:
                print("Round Draw")
            elif (uselect == 'Rock' and Cchoice == 'Scissor') or \
                 (uselect == 'Paper' and Cchoice == 'Rock') or \
                 (uselect == 'Scissor' and Cchoice == 'Paper'):
                print("You win this round")
                Ucount += 1
            else:
                print("Computer wins this round")
                Ccount += 1

        print("\nFinal Result:")
        print(f"Your score: {Ucount}")
        print(f"Computer score: {Ccount}")

        if Ucount > Ccount:
            print("You win the game! 🎉")
        elif Ccount > Ucount:
            print("Computer wins the game! 🤖")
        else:
            print("The game is a draw.")
    else:
        print("Exiting the game. Goodbye!")
        break
