import random as rand

print("Welcome to the number guessing game:")

while True:
    comp_int = rand.randint(0, 9)
    attempts = 3

    for chance in range(1, attempts + 1):
        try:
            user_int = int(input(f"Attempt {chance}/{attempts} - Enter a number from 0 to 9: "))

            if user_int not in range(0, 10):
                print(" Numbers only from 0 to 9 are valid!")
                continue  # does not count as an attempt

            if comp_int == user_int:
                print(" Congrats! Your guess is right!")
                print("The number is", comp_int)
                break
            else:
                if chance < attempts:
                    print(" Wrong guess! Try again:")
                else:
                    print(" Out of chances! The number was", comp_int)

        except ValueError:
            print(" Invalid input! Please enter a valid number.")

    play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
    if play_again != "yes":
        print("Thanks for playing! Goodbye.")
        break
