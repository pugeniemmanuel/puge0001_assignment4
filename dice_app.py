import random
import time

def roll_single(sides):
    return random.randint(1, sides)

def roll_multiple(sides, amount):
    rolls = []
    for _ in range(amount):
        rolls.append(roll_single(sides))
    return rolls

def main():
    print("Dice Roller")

    while True:
        print("\nChoose dice type:")
        print("1. d6 (6-sided)")
        print("2. d8 (8-sided)")
        print("3. d10 (10-sided)")
        print("4. d20 (20-sided)")
        print("5. Exit")

        option = input("Option: ")

        if option == "5":
            print("Goodbye!")
            break

        dice_map = {
            "1": 6,
            "2": 8,
            "3": 10,
            "4": 20
        }

        if option not in dice_map:
            print("Invalid choice.")
            continue

        sides = dice_map[option]
        amount = int(input("How many dice do you want to roll? "))

        print("\nRolling...")
        time.sleep(0.6)

        results = roll_multiple(sides, amount)
        print("Results:", results)
        print("Total:", sum(results))


main()
