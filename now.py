import random

print("📖 Welcome to Advanced Story Builder!")

# get characters
name1 = input("Enter first character name: ")
name2 = input("Enter second character name: ")
place = input("Enter a place: ")
action = input("Enter an action (running, dancing, fighting): ")
object_ = input("Enter an object: ")
emotion = input("Enter an emotion (happy, scared, excited): ")

# random twists
events = [
    "suddenly a mysterious sound appeared",
    "they found a hidden door",
    "a stranger started following them",
    "the sky suddenly changed colors",
    "they discovered a secret message"
]

endings = [
    "and became heroes of the city ⭐",
    "and promised to never speak about it again 🤫",
    "and their story went viral 🌍",
    "and it turned into a legendary adventure 🚀",
    "and they laughed about it forever 😂"
]

event = random.choice(events)
ending = random.choice(endings)

# story output
print("\n✨ Your Story ✨\n")

print(f"{name1} and {name2} went to {place}.")
print(f"They were feeling very {emotion} and decided to start {action}.")
print(f"While doing that, they were playing with a {object_}.")
print(f"Suddenly, {event}.")
print(f"{name1} looked at {name2} and said, 'This is getting strange!'")
print(f"But they didn’t stop and continued their adventure.")
print(f"In the end, they {ending}")