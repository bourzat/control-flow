print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.\n")

choice1 = input("You're at a cross road. Where do you want to go?\nType 'left' or 'right'\n> ").lower()

if choice1 == "left":
    choice2 = input("\nYou've come to a lake. There is an island in the middle of the lake.\nType 'wait' to wait for "
                    "a boat. Type 'swim' to swim across.\n> ").lower()

    if choice2 == "wait":
        choice3 = input("\nYou arrive at the island unharmed. There is a house with 3 doors.\nOne red, one yellow and "
                        "one blue. Which colour do you choose?\n> ").lower()

        if choice3 == "yellow":
            print("\nYou found the treasure! You Win!")
        elif choice3 == "red":
            print("\nIt's a room full of fire. Game Over.")
        elif choice3 == "blue":
            print("\nYou enter a room of beasts. Game Over.")
        else:
            print("\nYou chose a door that doesn't exist. Game Over.")
    else:
        print("\nYou get attacked by a trout. Game Over.")
else:
    print("\nYou fell into a hole. Game Over.")
