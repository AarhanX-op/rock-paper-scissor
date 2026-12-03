import random
choices = ["rock", "paper", "scissor"]

while True:
    op = random.choice(choices)
    win = f"\nCONGO! You won. Opponent chose {op}."
    lose = f"\nOH NO! You lose. Opponent chose {op}."
    print(f"\n<< Welcome To Rock, Paper, Scissors >>")
    you = input("\nEnter you're choice (rock, paper, scissor): ").lower()

    if(you==op):
        print(f"\nIt's a tie! Oponnent also chose {op}!")
        again = input(f"\nWanna play again (yes/no): ")
        if(again=="yes"):
            continue
        elif(again=="no"):
            print(f"\nOkay thanks for playing!")
            exit()
        else:
            print(f"\nInvalid Choice! I would take this as a no!")
            exit()
    elif(you=="rock" and op=="paper"):
        print(lose)
        again = input(f"\nWanna play again (yes/no): ")
        if(again=="yes"):
            continue
        elif(again=="no"):
            print(f"\nOkay thanks for playing!")
            exit()
        else:
            print(f"\nInvalid Choice! I would take this as a no!")
            exit()
    elif(you=="rock" and op=="scissor"):
        print(win)
        again = input(f"\nWanna play again (yes/no): ")
        if(again=="yes"):
            continue
        elif(again=="no"):
            print(f"\nOkay thanks for playing!")
            exit()
        else:
            print(f"\nInvalid Choice! I would take this as a no!")
            exit()
    elif(you=="paper" and op=="rock"):
        print(win)
        again = input(f"\nWanna play again (yes/no): ")
        if(again=="yes"):
            continue
        elif(again=="no"):
            print(f"\nOkay thanks for playing!")
            exit()
        else:
            print(f"\nInvalid Choice! I would take this as a no!")
            exit()
    elif(you=="paper" and op=="scissor"):
        print(lose)
        again = input(f"\nWanna play again (yes/no): ")
        if(again=="yes"):
            continue
        elif(again=="no"):
            print(f"\nOkay thanks for playing!")
            exit()
        else:
            print(f"\nInvalid Choice! I would take this as a no!")
            exit()
    elif(you=="scissor" and op=="rock"):
        print(lose)
        again = input(f"\nWanna play again (yes/no): ")
        if(again=="yes"):
            continue
        elif(again=="no"):
            print(f"\nOkay thanks for playing!")
            exit()
        else:
            print(f"\nInvalid Choice! I would take this as a no!")
            exit()
    elif(you=="scissor" and op=="paper"):
        print(win)
        again = input(f"\nWanna play again (yes/no): ")
        if(again=="yes"):
            continue
        elif(again=="no"):
            print(f"\nOkay thanks for playing!")
            exit()
        else:
            print(f"\nInvalid Choice! I would take this as a no!")
            exit()
    else:
        print("\nInvalid Choice!")
        continue
