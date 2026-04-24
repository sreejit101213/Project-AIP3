import re
import random
import json
from datetime import datetime
from colorama import Fore, init

init(autoreset=True)

# --- Data ---
destinations = {
    "beaches": ["Maldives", "Bora Bora", "Maui"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Paris", "Tokyo", "New York"]
}

jokes = [
    "Why don't programmers like nature? Too many bugs.",
    "Why do programmers prefer dark mode? Light attracts bugs.",
    "Why do Java devs wear glasses? Because they don't see sharp."
]

# Simulated weather + time
weather_data = {
    "paris": "Cloudy, 18°C",
    "tokyo": "Sunny, 25°C",
    "new york": "Rainy, 16°C"
}

# --- Memory ---
def save_memory(name, history):
    with open("memory.json", "w") as f:
        json.dump({"name": name, "history": history}, f)


def load_memory():
    try:
        with open("memory.json", "r") as f:
            return json.load(f)
    except:
        return {"name": None, "history": []}

# --- Utils ---
def normalize(text):
    return re.sub(r"\s+", " ", text.strip().lower())

# --- Features ---
def recommend():
    print(Fore.CYAN + "TravelBot: Beaches, mountains, or cities?")
    pref = normalize(input(Fore.YELLOW + "You: "))

    if pref in destinations:
        place = random.choice(destinations[pref])
        print(Fore.GREEN + f"Try {place}!")
    else:
        print(Fore.RED + "Invalid type.")


def packing():
    print(Fore.CYAN + "TravelBot: Where are you going?")
    loc = normalize(input(Fore.YELLOW + "You: "))

    print(Fore.GREEN + "Pack these:")
    if "beach" in loc:
        print("- Swimwear\n- Sunscreen")
    elif "mountain" in loc:
        print("- Jacket\n- Boots")
    else:
        print("- Essentials\n- Charger")


def joke():
    print(Fore.MAGENTA + random.choice(jokes))


def weather():
    print(Fore.CYAN + "City?")
    city = normalize(input(Fore.YELLOW + "You: "))
    print(Fore.GREEN + weather_data.get(city, "Weather unavailable"))


def time_now():
    now = datetime.now().strftime("%H:%M:%S")
    print(Fore.GREEN + f"Local time: {now}")


# --- NLP Notes ---
def nlp_notes():
    print(Fore.BLUE + "NLP could improve:")
    print("- Understanding intent beyond keywords")
    print("- Handling typos and natural language")


# --- Main Chat ---
def chat():
    memory = load_memory()

    if memory["name"]:
        name = memory["name"]
        print(Fore.CYAN + f"Welcome back {name}!")
    else:
        name = input(Fore.YELLOW + "Your name: ")

    history = memory["history"]

    commands = {
        "recommend": recommend,
        "packing": packing,
        "joke": joke,
        "weather": weather,
        "time": time_now,
        "nlp": nlp_notes
    }

    print(Fore.CYAN + "Type help for options.")

    while True:
        user = normalize(input(Fore.YELLOW + f"{name}: "))
        history.append(user)

        if re.search(r"exit|bye", user):
            save_memory(name, history)
            print(Fore.CYAN + "Goodbye!")
            break

        matched = False
        for key in commands:
            if re.search(key, user):
                commands[key]()
                matched = True
                break

        if not matched:
            print(Fore.RED + "I didn't understand. Try: recommend, weather, time, joke")


if __name__ == "__main__":
    chat()
