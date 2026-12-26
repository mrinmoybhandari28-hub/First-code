import random
secret_number = random.randint(1,20)
attempts=0
print("------number guesing game(1 to 20)------")
while True:
    guess= int(input("enter your guess: "))
    attempts += 1
    if guess <secret_number:
        print("Too low ! try higher number.")
    elif guess > secret_number:
        print("Too high! Try a lower number ")
    else:
        print (f"congratulation ! you guessed { secret_number } in {attempts}attempts.")
        break