import random
from combat_class import Combetant, Opponent

def list_of_opponents():
    ls = []
    opponent_balanced = Opponent("Balanced", 25, 8, 8, 1, 1, 5, 5, 0.5)
    ls.append(opponent_balanced)
    opponent_physical = Opponent("Physical", 25, 11, 0, 2, 0, 8, 3, 0.5)
    ls.append(opponent_physical)
    opponent_magical = Opponent("Magical", 25, 0, 11, 0, 2, 3, 8, 0.5)
    ls.append(opponent_magical)
    random.shuffle(ls)
    return ls