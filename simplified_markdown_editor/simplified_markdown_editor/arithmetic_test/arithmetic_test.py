import random

LEVEL_DESCRIPTIONS = {
    1: "simple operations with numbers 2-9",
    2: "integral squares of 11-29",
}


def choose_level():
    while True:
        print("Which level do you want? Enter a number:")
        print("1 - simple operations with numbers 2-9")
        print("2 - integral squares of 11-29")
        choice = input().strip()
        if choice in ("1", "2"):
            return int(choice)
        print("Incorrect format.")


def generate_task(level):
    if level == 1:
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        op = random.choice(["+", "-", "*"])
        question = f"{a} {op} {b}"
        answer = eval(question)
    else:
        num = random.randint(11, 29)
        question = str(num)
        answer = num ** 2
    return question, answer


def get_user_answer():
    while True:
        user_input = input().strip()
        try:
            return int(user_input)
        except ValueError:
            print("Incorrect format.")


def main():
    level = choose_level()
    score = 0

    for _ in range(5):
        question, correct_answer = generate_task(level)
        print(question)
        user_answer = get_user_answer()
        if user_answer == correct_answer:
            print("Right!")
            score += 1
        else:
            print("Wrong!")

    save_choice = input(
        f"Your mark is {score}/5. Would you like to save the result? Enter yes or no.\n"
    ).strip()

    if save_choice in ("yes", "YES", "y", "Yes"):
        name = input("What is your name?\n").strip()
        with open("results.txt", "a", encoding="utf-8") as file:
            file.write(f"{name}: {score}/5 in level {level} ({LEVEL_DESCRIPTIONS[level]}).\n")
        print('The results are saved in "results.txt".')


if __name__ == "__main__":
    main()
