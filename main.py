from Character import Character
# create 3 new character
nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)
# make a list for the characters
characters = [nova, ember, ash]
# see if the game ends
exit = False
# keep the user in the main menu
while exit == False:
    print("ADVENTURE ARENA")
    print()
    print("1. View all characters")
    print("2. Attack another character")
    print("3. Use a potion")
    print("4. Train a character")
    print("5. Rest a character")
    print("6. Edit a character's profile")
    print("7. Exit")
    # make the user choose a option
    option = int(input("What do you want to do? "))
    # see if it is an avalible option
    while option < 1 or option > 7:
        print("Option not avalible")
        option = int(input("What do you want to do? "))
    if option == 1:
    # print info of every character
        for i in characters:
            i.show_info()
            print()
    if option == 2:
        # print out every character
        n = 0
        for c in characters:
            print(f"{n + 1}. {c.name}")
            n += 1
        # ask the user to pick an avalible attacker
        attacker = int(input("Choose an attacker: "))
        while attacker != 1 and attacker != 2 and attacker != 3:
            print("Not avalible")
            attacker = int(input("Choose an attacker: "))
        # ask the user to pick an avaliblr target
        target = int(input("Choose a target: "))
        while target != 1 and target != 2 and target != 3 or target == attacker:
            print("Not avalible")
            target = int(input("Choose an target: "))
        # Attacker attacks target
        (characters[attacker - 1]).attack(characters[target - 1])
    if option == 3:
        # print out every character
        n = 0
        for c in characters:
            print(f"{n + 1}. {c.name}")
            n += 1
        # ask the user to choose a character and use potion
        character = int(input("Choose a character: "))
        while character != 1 and character != 2 and character != 3:
            print("Not an option")
            character = int(input("Choose a character: "))
        (characters[character - 1]).use_potion()
    if option == 4:
        # print out every character
        n = 0
        for c in characters:
            print(f"{n + 1}. {c.name}")
            n += 1
        # ask the user to choose a character and train
        character = int(input("Choose a character: "))
        while character != 1 and character != 2 and character != 3:
            print("Not an option")
            character = int(input("Choose a character: "))
        characters[character - 1].train()
    if option == 5:
        # print out every character
        n = 0
        for c in characters:
            print(f"{n + 1}. {c.name}")
            n += 1
        # ask the user to choose a character and rest
        character = int(input("Choose a character: "))
        while character != 1 and character != 2 and character != 3:
            print("Not an option")
            character = int(input("Choose a character: "))
        characters[character - 1].rest()
    if option == 7:
        # end the game
        exit = True
    if option == 6:
        # print out every character
        n = 0
        for c in characters:
            print(f"{n + 1}. {c.name}")
            n += 1
        # ask the user to choose a character
        character = int(input("Choose a character: "))
        while character != 1 and character != 2 and character != 3:
            print("Not an option")
            character = int(input("Choose a character: "))
        # print the edit character menu
        print("EDIT CHARACTER PROFILE")
        print()
        print("1. Change name")
        print("2. Change role")
        print("3. Change attack power")
        print("4. Return to main menu")
        choice = int(input("What do you wany to do? "))
        # check if it is avalible choice
        if choice != 1 and choice != 2 and choice != 3 and choice != 4:
            print("error")
        elif choice == 1:
            new_name = input("What do you want to change the name to? ")
            # change the name of the character
            characters[character - 1].change_name(new_name)
        elif choice == 2:
            new_role = input("What role do you want to change to? ")
            # change the role of the character
            characters[character - 1].change_role(new_role)
        elif choice == 3:
            new_attack_power = int(input("How much attack power do you want? "))
            # change the attack power of the character
            characters[character - 1].change_attack_power(new_attack_power)
        else:
            # finish the else statement
            continue
print("THE END")

# What is the name of your class? Which three variables refer to objects created from it?
# Character. nova, ember, and ash

# In nova.attack(ember), which object is self and which object is target?
# nova is self and ember is target

# Why does Ash’s health stay the same when Nova attacks Ember?
# Because there are no action do to object ash

# What happens if a character with 10 health takes 25 damage?
# It's health becomes 0

# After nova.change_name("Blaze"), why does the menu display Blaze even though the variable is still called nova?
# Because it only changes the name in the object, not the object itself