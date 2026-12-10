import random

print("=== Urdu / Pashto Word Quiz ===")
print("Learn Pashto & Urdu in a fun way!")
print("--------------------------------")

name = input("Enter your name: ")
print(f"\nAssalam-o-Alaikum, {name}! Welcome!")

print("\nChoose Your Mode:")
print("1. Pashto Mode")
print("2. Urdu Mode")
print("3. Mixed Mode (Both)")

mode = input("Enter 1, 2 or 3: ")

# English -> [Pashto, Urdu]
words = [
    ("Water", "Oba", "Pani"),
    ("Food", "Doday", "Khana"),
    ("Friend", "Malgaray", "Dost"),
    ("Mother", "Mor", "Ammi"),
    ("Father", "Plar", "Abbu"),
    ("Sun", "Nmar", "Suraj"),
    ("Moon", "Spogmay", "Chand"),
    ("Love", "Meena", "Mohabbat"),
    ("Book", "Kitab", "Kitab"),
    ("House", "Kor", "Ghar"),
]

random.shuffle(words)
score = 0

for english, pashto, urdu in words:
    # Decide which language to ask
    if mode == "1":
        correct = pashto
        language = "Pashto"
        all_answers = [w[1] for w in words]
    elif mode == "2":
        correct = urdu
        language = "Urdu"
        all_answers = [w[2] for w in words]
    else:
        # Mixed mode - randomly pick Pashto or Urdu
        if random.choice([True, False]):
            correct = pashto
            language = "Pashto"
            all_answers = [w[1] for w in words]
        else:
            correct = urdu
            language = "Urdu"
            all_answers = [w[2] for w in words]

    # Make 4 options
    wrong = random.sample([x for x in all_answers if x != correct], 3)
    options = wrong + [correct]
    random.shuffle(options)

    print(f"\nWhat is '{english}' in {language}?")
    print(f"A. {options[0]}")
    print(f"B. {options[1]}")
    print(f"C. {options[2]}")
    print(f"D. {options[3]}")

    choice = input("Your answer (A/B/C/D): ").upper().strip()
    letters = {"A": 0, "B": 1, "C": 2, "D": 3}

    if choice in letters and options[letters[choice]] == correct:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! Correct is: {correct}")

print("\n=== FINAL RESULT ===")
print(f"{name}, Your Score: {score} / {len(words)}")

if score >= 8:
    print("Daer Kha! Shabash! You are a Pro! 🌟")
elif score >= 5:
    print("Great Job! Keep Learning!")
else:
    print("Good Try! Play Again!")
