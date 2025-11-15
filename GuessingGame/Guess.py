import random 

easy_level = ["Cards","Coffee","Book","Door"]
medium_level = ["Coding","Planet","Laptop","Garden"]
hard_level = ["Universe","Developer","Charger","Computation"]

print("Welcome to the PASSWORD GUESSING GAME!")
print("Choose difficulty level : Easy, Medium, Hard")

level = input("Enter difficulty level : ").lower()

if level == "easy":
    secret = random.choice(easy_level)
elif level == "medium":
    secret = random.choice(medium_level)
elif level == "hard":
    secret = random.choice(hard_level)
else:
    print("Incvalid Choice ! Default - Easy Level.")
    secret = random.choice(easy_level)

attempts = 0
print("\nGuess the Secret Password !")

while True:
    guess = input("Enter your guess : ").lower()
    attempts += 1

    if guess == secret.lower():
        print(f"Congratulations! You've guessed the password '{secret}' in {attempts} attempts.")
        break

    hint = ""

    for i in range(len(secret)):
        if i <len(guess) and guess[i]==secret[i]:
            hint += secret[i]
        else:
            hint += "_"

    print("Hint : ", hint)

print("GAME OVER!")