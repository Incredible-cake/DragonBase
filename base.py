class Base:
    def __init__(self, treasure, metals, plants, trap_lvl):
        self.treasure = treasure
        self.metals = metals
        self.plants = plants
        self.trap_lvl = trap_lvl

base = Base(20, 20, 20, 0)

def raid(base):
    print(
        "Select a loctaion to raid\n"
        "1 The golden cities\n"
        "2 The iron mountains\n"
        "3 The magical forests\n"
        "4 Nevermind, I've changed my mind"
    )
    choice = input("input a number")
    if choice == "1":
        base.treasure += 100
        print(f"You raided 100 treasure, you now have {base.treasure} treasure")
    elif choice == "2":
        base.metals += 100
        print(f"You raided 100 metals, you now have {base.metals} metal")
    elif choice == "3":
        base.plants += 100
        print(f"You raided 100 plants, you now have {base.plants} plants")
    elif choice == "4":
        print("Action cancelled")
    else:
        print("Invalid input, action cancelled due to indecisiveness")