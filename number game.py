import random 
playing = True
number= str(random.randint(0, 9))
print("i will generate a number between 0 and 9, you have to guess it")
print("the game ends when you get 1 hero")
while playing:
    guess = input("guess the number: ")
    if guess == number:
        print("you guessed it right")
        print("number was: ", number)
        break
    else:
        print("wrong guess, try again")