from os import system
from time import sleep
from random import randint
from datetime import datetime

correct_pass = "sarinana"
attempts = 0

 # get user pass
while True:
    password = input("Enter the password: ")
    if password == correct_pass:
        print("Welcome!")
        system("cls")
        break

    elif password == "":
        print("Password cannot be empty! ")
        sleep(2)
        system("cls")

    else:
        print("Wrong password! Please try again..")
        attempts += 1
        sleep(2)
        system("cls")
        
 # if pass wrong
        if attempts == 5:
            print("Too many wrong attempts. Wait 5 seconds..")
            sleep(5)
            system("cls")
        elif attempts == 10:
            print("Too many wrong attempts. Wait 10 seconds..")
            sleep(10)
            system("cls")
        elif attempts == 15:
            print("Too many wrong attempts. Wait 20 seconds..")
            sleep(20)
            system("cls")
 
# Level
while True:

    while True:
            Level = int(input("Choose your Level (4 to 8): "))
            if Level not in range(4,9):
                print("Please enter a number between 4 and 8.")
            else:
                system("cls")
                break

    # random secret number
    lower = 10**(Level -1)
    upper = 10**(Level) -1
    secret_number = randint(lower, upper)

    # guess
    print("Game started! Now guess your number..")
    sleep(2)

    start_time = datetime.now()
    greater_count = 0
    lesser_count = 0

    while True:
        guess = int(input("Enter your guess: "))

        if guess < secret_number:
            print("Bigger!")
            lesser_count += 1

        elif guess > secret_number:
            print("Lesser!")
            greater_count += 1
        else:
            print("Congratulations! You guessed it!")
            system("cls")
            break

    end_time = datetime.now()

    # round
    print("Game Complete - Let's Review Your Performance:")
    print("Level: ", Level)
    print("Guess too low: ",lesser_count, "times")
    print("Guess too high: ",greater_count, "times")
    print("Time taken: ",end_time - start_time)

    # continue
    again = input("Do you want to play again?(yes-etc): ")
    if again != "yes":
        print("Byeee!")
        break


#SARINA "Number Guessing Project"
