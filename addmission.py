age = int(input("Enter your age: "))
adult = input("Accompanied by an adult? (yes/no): ").lower()
ticket = input("Valid ticket? (yes/no): ").lower()

if ((age >= 13 or adult == "yes") and ticket == "yes"):
    print("Entry Allowed")
else:
    print("Entry Denied")