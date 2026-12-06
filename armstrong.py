
# Armstrong Number Checker Project

def is_armstrong(num):
    digits = str(num)
    power = len(digits)

    total = sum(int(digit) ** power for digit in digits)

    return total == num


def check_armstrong():
    num = int(input("\nEnter a number: "))

    if num < 0:
        print("Please enter a positive number.")
    elif is_armstrong(num):
        print(f"{num} is an Armstrong Number!")
    else:
        print(f"{num} is not an Armstrong Number.")


def armstrong_in_range():
    start = int(input("\nEnter starting number: "))
    end = int(input("Enter ending number: "))

    if start < 0 or end < start:
        print("Please enter a valid range.")
        return

    print("\nArmstrong Numbers:")

    found = False

    for num in range(start, end + 1):
        if is_armstrong(num):
            print(num, end=" ")
            found = True

    if not found:
        print("No Armstrong Numbers found.")

    print()


def main():
    while True:
        print("\n===== ARMSTRONG NUMBER PROJECT =====")
        print("1. Check Armstrong Number")
        print("2. Find Armstrong Numbers in Range")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            check_armstrong()

        elif choice == "2":
            armstrong_in_range()

        elif choice == "3":
            print("Thank you for using the project!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
