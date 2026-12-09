import random

chances = 0
number = random.randint(1,100)
is_running = True

print("Guess a number from 1 to 100")

print("Select your Difficulty: ")
print("1. Easy (10 chances)")
print("2. Medium (5 chances)")
print("3. Hard (3 chances)")
while is_running:
    while True:
        difficulty = int(input("Enter your choice: "))
        if difficulty < 1 or difficulty > 3:
            print("Enter a number between 1 and 3")
        else:
            break
    match difficulty:
        case 1:
            chances = 10
        case 2:
            chances = 5
        case 3:
            chances = 3

    for x in range(chances):
        print("Enter your guess: ")
        guessed_number = int(input())
        if guessed_number < number:
            print("The number is higher")
        elif guessed_number > number:
            print("The number is lower")
        else:
            print("You guessed right")
            break
    if input("Do you want to play another round? y/N: ").lower() == "n":
        is_running = False

