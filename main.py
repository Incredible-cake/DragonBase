#this is from where the main function will run

from combat_class import Combetant, Opponent, Dragon, init_dragon
from opponents_list import list_of_opponents
from battle_mechanic import battle
from base import base
from raid_shop import raid, shop
from prep_timeloop import prep_loop
from hostility import print_hostility, raid_hostility, victory_hostility, initiate_stats

def main():
    dragon = init_dragon()
    print("These are your stats:")
    dragon.print_stats()
    opponent_list = list_of_opponents()
    #print(opponent_list[0].name, opponent_list[1].name, opponent_list[2].name)
    while opponent_list != []:
        print_hostility()
        print("This is your next opponent:")
        initiate_stats(opponent_list[0])
        opponent_list[0].print_stats()
        prep_loop(dragon, base, opponent_list[0], 8)
        battle_outcome = battle(opponent_list[0], dragon, base)
        if battle_outcome == 1:
            defeated = opponent_list.pop(0)
            if opponent_list != []:
                print(f"You have defeated {defeated.name} and have earned a victory point!")
                victory_hostility()
            # for i in opponent_list:
            #     print(i.name)
        if battle_outcome == 0:
            print("Game over")
            return
    print("Congratulations, you have defeated all opponents! You win!")

main()