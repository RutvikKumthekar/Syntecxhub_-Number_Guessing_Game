import random

def choose_difficulty():
    print("\nSelect Difficulty Level: ")
    print("1. Easy (1 - 10)")
    print("2. Medium (1 - 50)")
    print("3. Hard (1 - 100)")

    while True:
        choice = input("Choose 1, 2, or 3: ").strip()
        if choice == '1':
            return 1, 10
        elif choice == '2':
            return 1, 50
        elif choice == '3':
            return 1, 100
        else:
            print("Invalid Choice, try again.")

def play_game(low, high):
    number = random.randint(low, high)
    attempts = 0

    print(f"\nI'm thinking of a number between {low} and {high}.")

    while True:
        guess = input("Take a guess: ").strip()

        if not guess.isdigit():
            print("Please enter a valid number.")
            continue

        guess = int(guess)
        attempts += 1

        if guess < number:
            print("Too low!")
        elif guess > number:
            print("Too high!")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            return attempts
        
def main():
    best_score = None

    print("---- NUMBER GUSSING GAME ----")

    while True:
        low, high = choose_difficulty()
        attempts = play_game(low, high)

        if best_score is None or attempts < best_score:
            best_score = attempts
            print(f"New best score: {best_score} attempts!")
        else:
            print(f"Best score so far: {best_score} attempts.")

        again = input("Play again? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for playing! Goodbye.")

if __name__ == "__main__":
    main()
        
    