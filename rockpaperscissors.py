import random 

options = ("rock", "paper", "scissors", "god")
player = None
computer = random.choice(options)
tie = False

while player not in options:
    player = input("enter a choice (rock, paper, scissors): ")

print(f"Player: {player}")
print(f"Computer: {computer}")

if player == computer: 
    print("Tie go again!")
    tie = True

elif player == "god" and computer == "scissors":
    print("you win, by cheating you loser!)")

elif player == "god" and computer == "rock":
    print("you win, by cheating you loser!)")

elif player == "god" and computer == "paper":
    print("you win, by cheating you loser!")

elif player == "rock" and computer == "scissors":
    print("you win!")
    
elif player == "paper" and computer == "rock":
    print("you win!")
    
elif player == "scissors" and computer == "paper":
    print("you win!")

else: 
    print("you lose! haha")

if tie == True:
    
    options = ("rock", "paper", "scissors")
    player = None
    computer = random.choice(options)
    tie = False
    
    while player not in options:
        player = input("enter a choice (rock, paper, scissors): ")
    
    print(f"Player: {player}")
    print(f"Computer: {computer}")
    
    if player == computer: 
    
        print("Tie go again!")


    elif player == "rock" and computer == "scissors":
        print("you win!")
        
    elif player == "paper" and computer == "rock":
        print("you win!")
        
    elif player == "scissors" and computer == "paper":
        print("you win!")

    else: 
        print("you lose haha!!")
