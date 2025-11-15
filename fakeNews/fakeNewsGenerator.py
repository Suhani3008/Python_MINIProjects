import random

sports_list = ["cricket match", "football", "tennis session", "badminton warm-up", "hockey"]

sports_Person_list = ["Virat Kohli", "Lionel Messi", "Serena Williams", "Roger Federer", "Megan Rapinoe"]

sports_Activity = ["arguing with their own shadow",
    "running in the wrong direction with full confidence",
    "celebrating someone else point",
    "training with an invisible ball",
    "challenging a referee to a dance battle",
    "slipping, sliding, and pretending it was part of the move",
    "lecturing the scoreboard for being rude",
    "trying a trick shot that defied all physics",
    "calling a timeout no one approved",
    "confusing a fan for the coach and following instructions"]

sports_location = [
    "in the middle of the stadium",
    "right outside the practice nets",
    "near the vending machine",
    "next to the wrong team’s bench",
    "in the parking lot for no reason",
    "at the entrance gate like a superstar",
    "inside a random practice session",
    "near the commentary box",
    "behind the goalpost hiding dramatically",
    "right under the scoreboard they were yelling at"
]



bollywood_list = ["Shah Rukh Khan", "Aamir Khan", "Salman Khan", "Deepika Padukone", "Priyanka Chopra"]

bollywood_Location = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata"]

bollywood_Activity = [ "Spotted at a cafe arguing with a waiter about sugar-free chai",
    "Seen shopping for things nobody has ever heard of",
    "Attending a secret meeting that was not actually secret",
    "On a vacation but still pretending it's for a movie role",
    "At a charity event accidentally donating someone else wallet",
    "Celebrated a festival that doesn not even exist",
    "Declared war in public because someone took their parking spot",
    "Caught trying to bribe Google Maps to reduce traffic",
    "Seen running away from their gym trainer",
    "Spotted giving motivational speeches to pigeons"]

choice = input("Choose the category for fake news headlines (sports/bollywood): ").strip().lower()

if choice == 'sports':
        while True:
            name = random.choice(sports_Person_list)
            a = random.choice(sports_list)
            b = random.choice(sports_location)
            c = random.choice(sports_Activity)      

            print(f"Breaking News : {name} {a} {c} in {b}")

            user_input = input("Do you want another headline ? (yes/no):").strip().lower()

            if user_input == 'no':
                    break
            
elif choice == 'bollywood':
       while True:
            a = random.choice(bollywood_list)
            b = random.choice(bollywood_Location)
            c = random.choice(bollywood_Activity)      

            print(f"Breaking News : {a} {c} in {b}")

            user_input = input("Do you want another headline ? (yes/no):").strip().lower()

            if user_input == 'no':
                    break

        
print("\n Thanks for using the Fake News Headline Generator")
        