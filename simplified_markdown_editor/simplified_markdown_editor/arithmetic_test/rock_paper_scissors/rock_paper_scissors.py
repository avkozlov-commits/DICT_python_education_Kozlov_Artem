import random


def load_rating(user_name):
    try:
        with open("rating.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) == 2 and parts[0] == user_name:
                    return int(parts[1])
    except FileNotFoundError:
        pass
    return 0


def get_options():
    raw_options = input().strip()
    if not raw_options:
        return ["rock", "paper", "scissors"]
    return [opt.strip() for opt in raw_options.split(",") if opt.strip()]


def determine_winner(user_choice, computer_choice, options):
    if user_choice == computer_choice:
        return "draw"

    idx = options.index(user_choice)
    # Формируем список всех остальных опций, начиная с тех, что идут после выбора игрока
    rotated = options[idx + 1 :] + options[:idx]
    half = len(rotated) // 2
    beaten_by = rotated[:half]

    if computer_choice in beaten_by:
        return "lose"
    return "win"


def main():
    user_name = input("Enter your name: ").strip()
    print(f"Hello, {user_name}")

    score = load_rating(user_name)
    options = get_options()
    print("Okay, let's start")

    while True:
        user_input = input().strip()

        if user_input == "!exit":
            print("Bye!")
            break
        elif user_input == "!rating":
            print(f"Your rating: {score}")
        elif user_input in options:
            computer_choice = random.choice(options)
            outcome = determine_winner(user_input, computer_choice, options)

            if outcome == "draw":
                print(f"There is a draw ({computer_choice})")
                score += 50
            elif outcome == "win":
                print(f"Well done. The computer chose {computer_choice} and failed")
                score += 100
            else:
                print(f"Sorry, but the computer chose {computer_choice}")
        else:
            print("Invalid input")


if __name__ == "__main__":
    main()
