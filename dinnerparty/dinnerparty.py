import random

print("Enter the number of friends joining (including you):")
num_friends = int(input())

if num_friends <= 0:
    print("\nNo one is joining for the party")
else:
    print("\nEnter the name of every friend (including you), each on a new line:")
    friends = {}
    for _ in range(num_friends):
        name = input()
        friends[name] = 0

    print("\nEnter the total amount:")
    total_amount = float(input())

    print('\nDo you want to use the "Who is lucky?" feature? Write Yes/No:')
    choice = input()

    if choice == "Yes":
        lucky_one = random.choice(list(friends.keys()))
        print(f"\n{lucky_one} is the lucky one!")
        split_amount = round(total_amount / (num_friends - 1), 2)
        if split_amount.is_integer():
            split_amount = int(split_amount)
        for name in friends:
            friends[name] = 0 if name == lucky_one else split_amount
    else:
        print("\nNo one is going to be lucky")
        split_amount = round(total_amount / num_friends, 2)
        if split_amount.is_integer():
            split_amount = int(split_amount)
        for name in friends:
            friends[name] = split_amount

    print("\n" + str(friends))
