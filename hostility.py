hostility = 1.0

def print_hostility():
    print(f"Current hostility is {hostility}")

def raid_hostility():
    global hostility
    hostility += 0.1
    print("Hostility increased by 0.1")

def victory_hostility():
    global hostility
    hostility += 0.5
    print("Hostility incresed by 0.5")

def initiate_stats(opponent):
    global hostility
    opponent.health *= hostility
    opponent.p_attack *= hostility
    opponent.p_defence *= hostility
    opponent.m_attack *= hostility
    opponent.m_defence *= hostility