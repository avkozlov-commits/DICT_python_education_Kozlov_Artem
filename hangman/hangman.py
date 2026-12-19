import random

def play_game():
    words = ['python', 'java', 'javascript', 'php']
    secret = random.choice(words)
    hidden = list("-" * len(secret))
    guessed_letters = set()
    attempts = 8

    while attempts > 0 and "-" in hidden:
        print("\n" + "".join(hidden))
        letter = input("Input a letter: ")

        if len(letter) != 1:
            print("You should input a single letter")
            continue
        if not ('a' <= letter <= 'z'):
            print("Please enter a lowercase English letter")
            continue
        if letter in guessed_letters:
            print("You've already guessed this letter")
            continue

        guessed_letters.add(letter)

        if letter in secret:
            for i in range(len(secret)):
                if secret[i] == letter:
                    hidden[i] = letter
        else:
            print("That letter doesn't appear in the word")
            attempts -= 1

    if "-" not in hidden:
        print("\n" + "".join(hidden))
        print(f"You guessed the word {secret}!")
        print("You survived!")
    else:
        print("You lost!")

print("HANGMAN")
while True:
    command = input('Type "play" to play the game, "exit" to quit: ')
    if command == "play":
        play_game()
    elif command == "exit":
        break
