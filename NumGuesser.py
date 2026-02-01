from random import randint
EASY_LEVEL=10
HARD_LEVEL=5


#Prevent using GLOBAL function on variables and rather find alternatives
#You should use GLOBAL function on Constants
#Function to check users answer 
def check_answer(user_guess,a_answer,turns):
    if user_guess>a_answer:
        print("Too High")
        return turns -1
    elif user_guess<a_answer:
        print("Too low")
        return turns -1
    else:
        print(f"You got it, the answer was {a_answer}")   
        
        
 #Function to set difficulty
def set_difficulty():
        level=input("Choose your difficulty:Easy or Hard\n")
        if level== "easy":
            return EASY_LEVEL
        else:
            return HARD_LEVEL            


def game():
    #Choosing a random number between 1 and 100
    print("Welcome to number thinking game")
    print("I am thinking of a numbear between 1 and 100")
    answer=randint(1,100)


    

    turns=set_difficulty()
    

    #Asking the user to input a number
    guess= 0
    while guess!= answer:
        print(f"You have {turns} turns to guess the number")
        guess=int(input("Enter your number: "))
        turns=check_answer(guess,answer,turns)
        if turns==0:
            print("You've run out of turns. You Lose")
            return
            
    

game()

