# 1 - Import the random module
import random

# 2 - Create subjects
subjects = [
    "Nabil Bro",
    "Adnan Khan",
    "Peter Parker",
    "Gofo Vai",
    "Lord Shadow",
    "Niloy Das",
]

# 3 - Create actions
actions = [
    "launched",
    "cancelled",
    "is eating with",
    "is dancing with",
    "ordered",
    "met",
    "argued with",
]

# 4 - Create places or things
places_or_things = [
    "at Dhanmondi Lake",
    "in Cox's Bazar",
    "at Sonaimuri",
    "with a mysterious girl",
    "at Cumilla",
    "in Dhaka city",
    "with boys",
]

# 5 - Start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f"Breaking News: {subject} {action} {place_or_thing}!"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        break
    elif user_input == "yes":
        continue

HISTORY_FILE = "headlineHistory.txt"

user_file = input("\nDo you want to Save this funny text (yes/no):").lower()
if user_file == "yes":
    with open(HISTORY_FILE, "a") as f:
        f.write(headline)
    print(headline)
elif user_file == "no":
    with open(HISTORY_FILE, "w") as f:
        print("History cleared")

# 6 - Print goodbye message
print("\nThanks for using the Fake News Headline Generator. Have fun!")