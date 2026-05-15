from base import base
from raid_shop import raid, shop

def prep_loop(dragon, base, opponent, timecount):
    while timecount > 0:
        output = 0
        print(f"{timecount} day(s) before {opponent.name} arrives")
        print(
            "What do you want to do?\n"
            "1 raid for loot\n"
            "2 purchase upgrades\n"
            "3 check stats"
        )
        choice = input("input a number")
        if choice == "1":
            output = raid(base)
        elif choice == "2":
            output = shop(dragon, base)
        elif choice == "3":
            print(
                "------------------\n"
                "Here are the stats"
            )
            print("--Resources")
            base.print_resources()
            print("--Combat stats")
            dragon.print_stats()
            base.print_stats()
            print("--Opponent stats")
            opponent.print_stats()
            print("------------------")
        else:
            print("Invalid input, action cancelled due to indecisiveness")
        if output == 1:
            timecount -= 1