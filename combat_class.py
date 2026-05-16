class Combetant:
    def __init__(self, name, health, p_attack, m_attack, p_a_amount, m_a_amount, p_defence, m_defence):
        self.name = name
        self.health = health
        self.p_attack = p_attack
        self.m_attack = m_attack
        self.p_a_amount = p_a_amount
        self.m_a_amount = m_a_amount
        self.p_defence = p_defence
        self.m_defence = m_defence
    
    def print_stats():
        pass

#the class the enemies will use
class Opponent(Combetant):
    def __init__(self, name, health, p_attack, m_attack, p_a_amount, m_a_amount, p_defence, m_defence, t_avoindance):
        super().__init__(name, health, p_attack, m_attack, p_a_amount, m_a_amount, p_defence, m_defence)
        self.t_avoindance = t_avoindance
    
    def print_stats(self):
        stat_text = (
            f"name is {self.name}\n"
            f"health is {self.health}\n"
            f"p_attack is {self.p_attack}\n"
            f"p_attack_amount is {self.p_a_amount}\n"
            f"m_attack is {self.m_attack}\n"
            f"m_attack_amount is {self.m_a_amount}\n"
            f"p_defence is {self.p_defence}\n"
            f"m_defence is {self.m_defence}\n"
            f"trap avoidance is {self.t_avoindance}"
        )
        print(stat_text)

#the class the player will use
class Dragon(Combetant):
    def __init__(self, name, health, p_attack, m_attack, p_a_amount, m_a_amount, p_defence, m_defence):
        super().__init__(name, health, p_attack, m_attack, p_a_amount, m_a_amount, p_defence, m_defence)
    
    def print_stats(self):
        stat_text = (
            f"name is {self.name}\n"
            f"health is {self.health}\n"
            f"p_attack is {self.p_attack}\n"
            f"p_attack_amount is {self.p_a_amount}\n"
            f"m_attack is {self.m_attack}\n"
            f"m_attack_amount is {self.m_a_amount}\n"
            f"p_defence is {self.p_defence}\n"
            f"m_defence is {self.m_defence}"
        )
        print(stat_text)

#initialising the dragon
def init_dragon():
    d_name = ""
    while d_name == "":
        d_name = input("What is your dragon name?")
        if d_name == "":
            print("Answer me")
    return Dragon(d_name, 20, 8, 8, 1, 1, 5, 5)
     