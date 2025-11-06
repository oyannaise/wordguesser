import random

with open("words.txt") as f:
    words = [w.strip() for w in f.readlines()]

word = random.choice(words)
guessed = ["_"] * len(word)
attempts = 10
used_letters = set()

print("Welcome to the Word Guessing Game!")
print(f"The word has {len(word)} letters.")

while attempts > 0 and "_" in guessed:
    print("\nWord:", " ".join(guessed))
    print(f"Attempts left: {attempts}")
    print(f"Used letters: {', '.join(sorted(used_letters)) if used_letters else 'None'}")
    
    guess = input("Guess a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("Please enter a single letter.")
        continue
    if guess in used_letters:
        print("You already guessed that letter.")
        continue

    used_letters.add(guess)

    if guess in word:
        print("Correct!")
        for i, letter in enumerate(word):
            if letter == guess:
                guessed[i] = guess
    else:
        print("Wrong!")
        attempts -= 1

if "_" not in guessed:
    print("\nYou win! The word was:", word)
else:
    print("\nYou lose! The word was:", word)
