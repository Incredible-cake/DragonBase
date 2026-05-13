#this is from where the main function will run

from combat_class import Combetant, Opponent, Dragon, init_dragon
from opponents_list import list_of_opponents
from battle_mechanic import battle
from base import base
from raid_shop import raid, shop
from prep_timeloop import prep_loop

def main():
    dragon = init_dragon()
    print("These are your stats:")
    dragon.print_stats()
    opponent_list = list_of_opponents()
    print(opponent_list[0].name, opponent_list[1].name, opponent_list[2].name)
    print("This is your first opponent:")
    opponent_list[0].print_stats()
    prep_loop(dragon, base, opponent_list[0], 8)
    battle_outcome = battle(opponent_list[0], dragon, base)
    # base.print_resources
    # raid(base)
    # base.print_resources
    # shop(dragon, base)
    # dragon.print_stats()
    # base.print_stats()

main()