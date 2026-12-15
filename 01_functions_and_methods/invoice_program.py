receipt = input("Would you like to print your receipt? (Y/N): ").strip().lower()


def invoice(name, amount, due_date):
    print("\nHello", name)
    print("Your total amount is: $", format(amount, ".2f"))
    print("Your payment is due on:", due_date)


if receipt == "y":
    invoice("Sam", 34.67, "01/09")
else:
    print("Thank you for visiting!")
