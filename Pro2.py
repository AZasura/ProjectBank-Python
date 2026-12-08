print("===================================")
print("       WELCOME TO ASURA HOTEL")
print("===================================")

name = input("Enter your full name: ")

while True:

    print("\n========== HOTEL MENU ==========")
    print("1. View Available Rooms")
    print("2. Book a Room")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\n======= AVAILABLE ROOMS =======")
        print("1. Single Room - TSh 40,000 per night")
        print("2. Double Room - TSh 80,000 per night")
        print("3. VIP Room    - TSh 150,000 per night")

    elif choice == "2":

        print("\n======= ROOM BOOKING =======")
        print("1. Single Room - TSh 40,000")
        print("2. Double Room - TSh 80,000")
        print("3. VIP Room    - TSh 150,000")

        room = input("Select room choice (1-3): ")

        if room == "1":
            room_name = "Single Room"
            price = 40000

        elif room == "2":
            room_name = "Double Room"
            price = 80000

        elif room == "3":
            room_name = "VIP Room"
            price = 150000

        else:
            print("Invalid room selection!")
            continue

        nights = int(input("Enter number of nights: "))

        if nights <= 0:
            print("Number of nights must be greater than zero!")

        else:
            total = price * nights

            print("\n======= BOOKING SUMMARY =======")
            print("Customer Name:", name)
            print("Room Type:", room_name)
            print("Price per Night: TSh", price)
            print("Number of Nights:", nights)
            print("Total Payment: TSh", total)

            confirm = input("\nConfirm booking? (yes/no): ")

            if confirm.lower() == "yes":
                print("\nBooking Successful!")
                print("Thank you for choosing Asura Hotel.")

            else:
                print("Booking Cancelled!")

    elif choice == "3":
        print("Thank you", name)
        print("Thank you for visiting Asura Hotel!")
        print("Your Welcome!")
        break