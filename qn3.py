number= 5

guess= int(input("guess a number between 1 and 9 : "))

while guess != number:
    print(" wrong guess, try again")

    guess = int(input("guess a number between 1 and 9 : "))

print("well guessed")