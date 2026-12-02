import random

attempts = 5

def display_rules():
    print("############################\n")
    print("Welcome to Guessing Number Game!! o(^▽^)o\n")
    print("you have to guess a number between 1 to 100.")
    print("you will have 5 attempts to guess it.\n")

def play_start(number, attempt=1):
    if attempt > attempts:
        print("Better Luck Next Time (>_<。) ")
        print("Correct number was: ", number)
        return
    guess = input("Attempt " + str(attempt) + "/5 - Enter your guess: ")
 
    try:
        guess = int(guess)
    except ValueError:
        print("please enter valid number.\n")
        return play_start(number, attempt)
    
    if guess < 1 or guess > 100:
        print("please enter btw 1 to 100.\n")
        return play_start(number, attempt)
        
    def check_guess(x, y):
        if x == y:
            return "correct" 
        elif x < y:
            return "low"
        else:
            return "high"
        
    result = check_guess(guess, number)
        
    if result == "correct":
         print("\nCongrats! you won,hurry! ╰(*°▽°*)╯ ")
         return 
     
    if result == "low":
        print("Go Higher Number.\n")
    else:
        print("Go Lower Number.\n")
    
    play_start(number, attempt + 1) 
            
#start the game    
display_rules()

randam_number = random.randint(1, 100)

play_start(randam_number)