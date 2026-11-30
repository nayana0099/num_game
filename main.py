import random

attempts = 5

def display_rules():
    print("Welcome to Guessing Number Game!!\n")
print("you have to guess a number between 1 to 100.")
print("you will have 5 attempts to guess it.\n")

def play_start(number, attempt=1):
    if attempt > attempts:
        print("Better Luck Next Time")
        print("Correct Answer was: ", number)
        return
 guess = input("Enter your guess:")
 
 