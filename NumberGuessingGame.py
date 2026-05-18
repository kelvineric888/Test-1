number = int(input("Enter your number and let another person play the game after you enter your number: "))
             
attempt = 5
won = False

print("Welcome to the number guessing game!")
print("I have picked a number from 1 to 50!")
print("Good luck guessing it and along the way I will give you hints! \n")

while attempt > 0 and not won:
    guess = int(input("Enter your guess: "))

    if guess == number:
        print("Congratulations! You have guessed the number!")
        won = True
    else:
        attempt = attempt - 1

        difference = abs(number - guess)


        if difference < 20:
            print("Ice cold")
        elif
            print("Cold")
        elif
            print("Warm")
        else:
            print("Hot")

        if attempt > 0:
            print("Remaining lives: ", end="")
            for i in range(attempt):
                print("lives", end="")
            print("\n")
if not won:
    print("Game Over!")
    print("The secret number was:", str(number))