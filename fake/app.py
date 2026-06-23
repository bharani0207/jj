import random

def guessing_game():
    secret = random.randint(1, 10)
    tries = 3

    print("Guess the number from 1 to 10")

    while tries > 0:
        guess = int(input("Your guess: "))
        if guess == secret:
            print("Correct!")
            return
        elif guess < secret:
            print("Too low")
        else:
            print("Too high")
        tries -= 1
        print("Tries left:", tries)

    print("Game over. The number was", secret)

if __name__ == "__main__":
    guessing_game()