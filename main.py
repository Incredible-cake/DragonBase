#this is from where the main function will run

from combat_class import Combetant, Opponent, Dragon, init_dragon
from opponents_list import list_of_opponents
from battle_mechanic import battle
from base import base, raid, shop

def main():
    dragon = init_dragon()
    print("These are your stats:")
    dragon.print_stats()
    # opponent_list = list_of_opponents()
    # print(opponent_list[0].name, opponent_list[1].name, opponent_list[2].name)
    # print("This is your first opponent:")
    # opponent_list[0].print_stats()
    # battle_outcome = battle(opponent_list[0], dragon)
    print(f"{base.treasure} treasure, {base.metals} metals, {base.plants} plants")
    raid(base)
    print(f"{base.treasure} treasure, {base.metals} metals, {base.plants} plants")
    shop(dragon, base)

main()