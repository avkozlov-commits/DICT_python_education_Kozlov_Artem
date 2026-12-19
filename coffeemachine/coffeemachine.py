class CoffeeMachine:
    def __init__(self):
        self.water = 400
        self.milk = 540
        self.beans = 120
        self.cups = 9
        self.money = 550
        self.state = "main"

    def prompt(self):
        prompts = {
            "main": "\nWrite action (buy, fill, take, remaining, exit):\n",
            "buy": "\nWhat do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino, back - to main menu:\n",
            "fill_water": "\nWrite how many ml of water you want to add:\n",
            "fill_milk": "Write how many ml of milk you want to add:\n",
            "fill_beans": "Write how many grams of coffee beans you want to add:\n",
            "fill_cups": "Write how many disposable cups of coffee you want to add:\n",
        }
        return prompts[self.state]

    def process_input(self, user_input):
        if self.state == "main":
            if user_input == "buy":
                self.state = "buy"
            elif user_input == "fill":
                self.state = "fill_water"
            elif user_input == "take":
                print(f"\nI gave you {self.money}")
                self.money = 0
            elif user_input == "remaining":
                self.print_state()
            elif user_input == "exit":
                self.state = "exit"
        elif self.state == "buy":
            if user_input == "1":
                self._make_coffee(250, 0, 16, 4)
            elif user_input == "2":
                self._make_coffee(350, 75, 20, 7)
            elif user_input == "3":
                self._make_coffee(200, 100, 12, 6)
            self.state = "main"
        elif self.state == "fill_water":
            self.water += int(user_input)
            self.state = "fill_milk"
        elif self.state == "fill_milk":
            self.milk += int(user_input)
            self.state = "fill_beans"
        elif self.state == "fill_beans":
            self.beans += int(user_input)
            self.state = "fill_cups"
        elif self.state == "fill_cups":
            self.cups += int(user_input)
            self.state = "main"

    def _make_coffee(self, req_water, req_milk, req_beans, cost):
        if self.water < req_water:
            print("Sorry, not enough water!")
        elif self.milk < req_milk:
            print("Sorry, not enough milk!")
        elif self.beans < req_beans:
            print("Sorry, not enough coffee beans!")
        elif self.cups < 1:
            print("Sorry, not enough disposable cups!")
        else:
            print("I have enough resources, making you a coffee!")
            self.water -= req_water
            self.milk -= req_milk
            self.beans -= req_beans
            self.cups -= 1
            self.money += cost

    def print_state(self):
        print("\nThe coffee machine has:")
        print(f"{self.water} of water")
        print(f"{self.milk} of milk")
        print(f"{self.beans} of coffee beans")
        print(f"{self.cups} of disposable cups")
        print(f"{self.money} of money")


machine = CoffeeMachine()
while machine.state != "exit":
    cmd = input(machine.prompt())
    machine.process_input(cmd)
