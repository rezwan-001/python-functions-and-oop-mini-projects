# This is only a basic PIN-checking example, not real account security.

DEMO_PIN = "1234"


def show_account():
    pin = input("Enter your PIN: ")

    if pin == DEMO_PIN:
        print("\nAccount Name: Sam Wilson")
        print("Account Number: 1234567890")
        print("Account Opening Date: 12/05/2022")
        print("Available Balance: $5,000")
    else:
        print("Incorrect PIN. Access denied.")


show_account()
