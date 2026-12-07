import random

choices = ["rock","paper","scissors"]

player2 = random.choice(choices)

rounds = 1


while rounds>0:
    print(f"Round {rounds}")
    player1 = input("Please input rock, paper, or scissors: ")
    player2 = random.choice(choices)
    
    if player1 == "rock" and player2 == "rock":
        print("You both chose rock.")
        print("It's a Tie!")
    
    elif player1 == "rock" and player2 == "paper":
        print("You chose rock and Player 2 chose paper.")
        print("You lose!")
    
    elif player1 == "rock" and player2 == "scissors":
        print("You chose rock and Player 2 chose scissors.")
        print("You win!")
        
    elif player1 == "paper" and player2 == "paper":
        print("You both chose paper.")
        print("It's a Tie!")
        
    elif player1 == "paper" and player2 == "rock":
        print("You chose paper and Player 2 chose rock.")
        print("You win!")
        
    elif player1 == "paper" and player2 == "scissors":
        print("You chose paper and Player 2 chose scissors.")
        print("You lose!")
        
    elif player1 == "scissors" and player2 == "scissors":
        print("You both chose scissors.")
        print("It's a Tie!")
        
    elif player1 == "scissors" and player2 == "rock":
        print("You chose scissors and Player 2 chose rock.")
        print("You lose!")
        
    elif player1 == "scissors" and player2 == "paper":
        print("You chose scissors and Player 2 chose paper.")
        print("You win!")
        
    else:
        print("Please input valid handsign.")
    
    rounds=rounds+1
    while rounds>=4:
        decision=input("Try again? 1 for yes and 2 for no: ")
        if decision=="1":
            rounds=1
        elif decision=="2":
            rounds=0
            
        else:
            print("Please enter valid input.")
            continue
        
        if rounds<1:
            print("Closing... Thank you for using the program!")
            break