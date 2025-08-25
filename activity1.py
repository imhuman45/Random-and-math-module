import random 
playing = True
number = str(random.randint(10,20))
print("I will generate a number from 10 t0 20 and you will guess one at a time")
print("The gam ends when  you win!")
while playing:
    guess = input("Give me our best guess: ")
    if number == guess:
        print("You win the game")
        print("The number was", number)
        break
    else: print("your guess isnt correct, try again. \n")
