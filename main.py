#this is from where the main function will run

from combat_class import Combetant, Opponent, Dragon, init_dragon

def main():
    dragon = init_dragon()
    print("These are your stats:")
    dragon.print_stats()

main()