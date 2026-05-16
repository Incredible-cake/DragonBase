#from hostility import victory_hostility

def battle(opponent, dragon, base):
    stored_health = dragon.health
    print(f"{opponent.name} comes for {dragon.name}")
    for i in range(base.trap_lvl):
        damage = 10 * (1 - opponent.t_avoindance)
        print(f"{opponent.name} is hit by a trap for {damage} damage")
        opponent.health -= damage
        if opponent.health <= 0:
            break
    for i in range(base.surprise_attacks):
        print(f"{dragon.name} performs a surprise attack!")
        for i in range(dragon.p_a_amount):
            damage = dragon.p_attack - opponent.p_defence
            if damage < 1:
                damage = 1
            print(f"{dragon.name} attacks with their claws for {damage} damage!")
            opponent.health -= damage
            if opponent.health <= 0:
                break
        if opponent.health <= 0:
            break
        for i in range(dragon.m_a_amount):
            damage = dragon.m_attack - opponent.m_defence
            if damage < 1:
                damage = 1
            print(f"{dragon.name} attacks with their fire breath for {damage} damage!")
            opponent.health -= damage
            if opponent.health <= 0:
                break
        if opponent.health <= 0:
            break
    while opponent.health > 0 and dragon.health > 0:
        #opponent attacks
        for i in range(opponent.p_a_amount):
            damage = opponent.p_attack - dragon.p_defence
            if damage < 1:
                damage = 1
            print(f"{opponent.name} attacks with a weapon for {damage} damage!")
            dragon.health -= damage
            if dragon.health <= 0:
                break
        if dragon.health <= 0:
            break
        for i in range(opponent.m_a_amount):
            damage = opponent.m_attack - dragon.m_defence
            if damage < 1:
                damage = 1
            print(f"{opponent.name} attacks with a spell for {damage} damage!")
            dragon.health -= damage
            if dragon.health <= 0:
                break
        if dragon.health <= 0:
            break
        #dragon attacks
        for i in range(dragon.p_a_amount):
            damage = dragon.p_attack - opponent.p_defence
            if damage < 1:
                damage = 1
            print(f"{dragon.name} attacks with their claws for {damage} damage!")
            opponent.health -= damage
            if opponent.health <= 0:
                break
        if opponent.health <= 0:
            break
        for i in range(dragon.m_a_amount):
            damage = dragon.m_attack - opponent.m_defence
            if damage < 1:
                damage = 1
            print(f"{dragon.name} attacks with their fire breath for {damage} damage!")
            opponent.health -= damage
            if opponent.health <= 0:
                break
        if opponent.health <= 0:
            break
        #health left after round
        print(f"{opponent.name} has {opponent.health} health left")
        print(f"{dragon.name} has {dragon.health} health left")
    if dragon.health <= 0:
        print (f"{opponent.name} wins with {opponent.health} health left")
        return 0
    elif opponent.health <= 0:
        print (f"{dragon.name} wins with {dragon.health} health left")
        input("Input any key to continue")
        dragon.health = stored_health
        base.victory_points += 1
        return 1