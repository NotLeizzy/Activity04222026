def make_coffee():
    """Displays steps to make coffee."""
    print("\n--- Making Coffee ---")
    print("1. Boil water.")
    print("2. Add coffee grounds to your cup.")
    print("3. Pour hot water, stir, and serve!")


def make_sandwich():
    """Displays steps to make a sandwich."""
    print("\n--- Making a Sandwich ---")
    print("1. Toast two slices of bread.")
    print("2. Spread condiments and add your favorite fillings.")
    print("3. Put the slices together and cut in half.")


def make_juice():
    """Displays steps to make juice."""
    print("\n--- Making Juice ---")
    print("1. Wash and chop fresh fruits.")
    print("2. Place them into the juicer or blender.")
    print("3. Pour into a glass and serve chilled.")


def prepare_order():
    """Asks the user for their choice and calls the correct function."""
    # Take user input and convert it to lowercase to handle accidental capitalization
    choice = (
        input("What do you want? (coffee/sandwich/juice): ")
        .strip()
        .lower()
    )

    # If-elif-else conditions to decide which function to call
    if choice == "coffee":
        make_coffee()
    elif choice == "sandwich":
        make_sandwich()
    elif choice == "juice":
        make_juice()
    else:
        print("\nSorry, that item is not on the menu!")


# Call the main function to run the program
prepare_order()