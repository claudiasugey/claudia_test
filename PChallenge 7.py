##Claudia S. Dominguez April 25 2026
# This program generates a list of numbers.
# The key is the number, and the value is the number multiplied by itself.
# The amount of numbers is determined by the user. ##Cambio2

def num():
    numbers = {}
    user_input = input("Enter a number: ")
    i = int(user_input)
    for num in range(1, i + 1):
        numbers[num] = num * num
    print(f"{'Key':<5}{'Value':<10}")
    for key, value in numbers.items():
        print(f"{key:<5}{value:<10}")


while True:
    num()

    again = input("\nRun again? Enter 1 for yes or press Enter to stop: ")

    if again != "1":
        break
