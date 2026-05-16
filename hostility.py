hostility = 1.0

def print_hostility():
    global hostility
    hostility = round(hostility, 3)
    print(f"Current hostility is {hostility}")

def raid_hostility():
    global hostility
    hostility += 0.05
    print("Hostility increased by 0.05")

def victory_hostility():
    global hostility
    hostility += 0.3
    print("Hostility incresed by 0.3")

def initiate_stats(opponent):
    global hostility
    opponent.health *= hostility
    opponent.health = round(opponent.health, 3)
    opponent.p_attack *= hostility
    opponent.p_attack = round(opponent.p_attack, 3)
    opponent.p_defence *= hostility
    opponent.p_defence = round(opponent.p_defence, 3)
    opponent.m_attack *= hostility
    opponent.m_attack = round(opponent.m_attack, 3)
    opponent.m_defence *= hostility
    opponent.m_defence = round(opponent.m_defence, 3)