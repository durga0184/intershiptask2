import random

print("=" * 40)
print("      RANDOM NUMBER GUESSING GAME")
print("=" * 40)

secret_number = random.randrange(1, 101)
attempts = 0

while True:
    try:
        user_guess = int(input("Guess a number (1-100): "))

        if user_guess < 1 or user_guess > 100:
            print("Please enter a number between 1 and 100.\n")
            continue

        attempts += 1

        if user_guess == secret_number:
            print("\n🎉 Congratulations!")
            print("You guessed the correct number:", secret_number)
            print("Total Attempts:", attempts)
            break

        difference = abs(secret_number - user_guess)

        if difference >= 20:
            print("❄️ Very Far! Try Again.\n")
        elif difference >= 10:
            print("🌤️ Close! Keep Trying.\n")
        else:
            print("🔥 Very Close! One More Try.\n")

    except ValueError:
        print("Invalid input! Please enter only integers.\n")