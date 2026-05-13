class Base:
    def __init__(self, treasure, metals, plants, victory_points, trap_lvl, surprise_attacks):
        self.treasure = treasure
        self.metals = metals
        self.plants = plants
        self.victory_points = victory_points
        self.trap_lvl = trap_lvl
        self.surprise_attacks = surprise_attacks
    
    def print_resources(self):
        stat_text = (
            f"treasure is {self.treasure}\n"
            f"metals is {self.metals}\n"
            f"plants is {self.plants}\n"
            f"victory points is {self.victory_points}"
        )
        print(stat_text)

    def print_stats(self):
        stat_text = (
            f"trap lvl is {self.trap_lvl}\n"
            f"surprise_attacks is {self.surprise_attacks}"
        )
        print(stat_text)

base = Base(20, 20, 20, 0, 0, 0)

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

def shop(dragon, base):
    bought = 0
    while bought < 2:
        print(f"Your resources are: {base.treasure} treasure, {base.metals} metals, {base.plants} plants, {base.victory_points} victory points")
        print(
            "What do you want to browse\n"
            "1 Regular shop\n"
            "2 Victory shop\n"
            "3 Nevermind, I've changed my mind"
        )
        choice = input("input a number")
        if choice == "1":
            output = "A"
            while output == "A":
                output = regular_shop(dragon, base)
                if output == 1:
                    bought += 1
                    if bought < 2:
                        sec_choice = None
                        while sec_choice != "Y" and sec_choice != "n":
                            sec_choice = input("Do you want to buy anything else? (Y/n)")
                            if sec_choice != "Y" and sec_choice != "n":
                                print("Invalid input, try again")
                        if sec_choice == "Y":
                            sec_output = "A"
                            while sec_output == "A":
                                sec_output = regular_shop(dragon, base)
                                if sec_output == 1:
                                    bought += 1

        elif choice == "2":
            output = "A"
            while output == "A" or output == 1:
                output = victory_shop(dragon, base)
        elif choice == "3":
            if bought > 0:
                return 1
            else:
                return 0
        else:
            print("Action failed, action cancelled due to indecisiveness")
    print(f"Your resources are: {base.treasure} treasure, {base.metals} metals, {base.plants} plants, {base.victory_points} victory points")
    choice = None
    while choice != "Y" and choice != "n":
        choice = input("Do you want to browse the victory shop? (Y/n)")
        if choice != "Y" and choice != "n":
            print("Invalid input, try again")
    if choice == "Y":
        output = "A"
        while output == "A" or output == 1:
            output = victory_shop(dragon, base)
    elif choice == "n":
        if bought > 0:
            return 1
        else:
            return 0
        

def regular_shop(dragon, base):
    print(f"Your resources are: {base.treasure} treasure, {base.metals} metals, {base.plants} plants")
    print(
        "What do you want to buy?\n"
        "1 p_attack up (50 m, 10 t)\n"
        "2 m_attack up (50 p, 10 t)\n"
        "3 p_defence up (50 m, 10 p)\n"
        "4 m_defence up (50 p, 10 m)\n"
        "5 health up (50 t, 10 p)\n"
        "6 trap_lvl up (50 t, 10 m)\n"
        "7 Nevermind, I've changed my mind"
    )
    choice = input("input a number")
    if choice == "1" and base.metals >= 50 and base.treasure >= 10:
        dragon.p_attack += 2
        base.metals -= 50
        base.treasure -= 10
        print("p_attack increased by 2")
        return 1
    elif choice == "2" and base.plants >= 50 and base.treasure >= 10:
        dragon.m_attack += 2
        base.plants -= 50
        base.treasure -= 10
        print("m_attack increased by 2")
        return 1
    elif choice == "3" and base.metals >= 50 and base.plants >= 10:
        dragon.p_defence += 2
        base.metals -= 50
        base.plants -= 10
        print("p_defence increased by 2")
        return 1
    elif choice == "4" and base.plants >= 50 and base.metals >= 10: 
        dragon.m_defence += 2
        base.plants -=50
        base.metals -=10
        print("m_defence increased by 2")
        return 1
    elif choice == "5" and base.treasure >= 50 and base.plants >= 10:
        dragon.health += 4
        base.treasure -= 50
        base.plants -= 10
        print("health increased by 2")
        return 1
    elif choice == "6" and base.treasure >= 50 and base.plants >= 10:
        base.trap_lvl += 1
        base.treasure -= 50
        base.metals -= 10
        print("trap_lvl increased by 1")
        return 1
    elif choice == "7":
        print("Action cancelled")
        return 0
    else:
        print("Action failed, action cancelled due to indecisiveness")
        return "A"

def victory_shop(dragon, base):
    print(f"Your resources are: {base.treasure} treasure, {base.metals} metals, {base.plants} plants, {base.victory_points} victory points")
    print(
        "What do you want to buy?\n"
        "1 p_attack_amount up (50 m, 1 v)\n"
        "2 m_attack_amount up (50 p, 1 v)\n"
        "3 surprise_attack up (50 t, 1 v)\n"
        "4 Nevermind, I've changed my mind"
    )
    choice = input("input a number")
    if choice == "1" and base.metals >= 50 and base.victory_points >= 1:
        dragon.p_a_amount += 1
        base.metals -= 50
        base.victory_points -= 1
        print("p_attack_amount increased by 1")
        return 1
    elif choice == "2" and base.plants >= 50 and base.victory_points >= 1:
        dragon.m_a_amount += 1
        base.plants -= 50
        base.victory_points -= 1
        print("m_attack_amount increased by 1")
        return 1
    elif choice == "3" and base.treasure >= 50 and base.victory_points >= 1:
        base.surprise_attacks += 1
        base.treasure -= 50
        base.victory_points -= 1
        print("surprise_attacks increased by 1")
        return 1
    elif choice == "4":
        print("action cancelled")
        return 0
    else:
        print("Action failed, action cancelled due to indecisiveness")
        return "A"