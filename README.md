This will be my first personal project.
Its a game where you gather resources, buy upgrades and fight opponents. Pretty simple right?
The opponents get stronger everytime you defeat one or gather resources.
You win once you beat all of them. Simple.
It's fully functional so I don't expect me or anyone else to add changes to it, but you can download and play it. If you want to change stats of the game or add more content for yourself, this readme will help you where to find what.

# Gameflow
An opponent is selected and their stats are modified based on hostility. The opponents are premade opponents, the order of their appearance is randomised.
You gather resources by raiding areas, you only get to raid one area per day. This will get you either treasure, metals or plants based on which area you raid. Raiding increases hostility.
You can use these resources to buy regular and victory upgrades. Upgrades improve your combat stats to prepare you for the coming battle. You can only buy 2 regular upgrades per day. Buying victory upgrades and browsing the shop don't cost time.
The fights will happen automatically after the timeperiod is over. In these fights, the traps from your base and surprise attacks happen first. Then, the player and opponent take turns attacking each other. First the opponent performs all their attacks, then the player does the same. Once one of the combetants goes down, the battle ends.
If the player loses a fight, its game over. If the player wins a fight, they get a victory point and hostility increases. Then a new opponent is chosen.
Once all the opponents are beaten, the player has won.

# Files
## main
This is the file where the main gameplay loop takes place. First the player and opponents are set up, then a loop where functions from other files of the project are called, and then an ending.

## base
This is the file where the stats and methods for the base are stored, these are stored in a class because this made the data easier to use in other functions. The data consists of the different resources you can gather and some combat stats that apply before combat.
The resources consist of: treasure, metals, plants and victorypoints. These are necessary for upgrades, where victorypoints are only usable for victory upgrades.
The combat stats are trap_lvl and surprise_attacks. trap_lvl does damage to the opponent per trap_lvl, surprise_attacks lets the player perform attacks before combat begins.
If you want to change the starting resources or the pre-battle combat stats, you can do so here.

## combat_class
This is where the classes for the combat objects are made. These have data for combat and a method for printing stats. The stats are the following:
name: the name of the combetant
health: a combetant loses when they lose all their health
p_attack: how much damage p(hysical) attacks do
p_attack_amount: how many p attacks are done in a round
m_attack: how much damage m(agical) attacks do
m_attack_amount: how many m attacks are done in a round
p_defence: how much damage you take form p attacks
m_defence: how much damage you take from m attacks

The opponents use the Opponent class, which as an extra stat:
trap_avoidance: how effective traps are
In this build, this stat is the same for all opponents (this means traps deal equal damage to all opponents).

The player uses the Dragon class, this one has no special stats.
The function for initialising a Dragon object for the player is also found here, you can use this to change the players starting stats.

## opponents_list
This is where all the premade opponents are found, they are put in a list which is then shuffled.
If you have fun ideas for opponents, you can add them here.

## raid_shop
This is where the functions are for raiding and shopping.
Raiding uses the raid fuction. Shopping uses the shop function, which uses the regular_shop function and the victory_shop function.
If you want to change the values for raiding and shopping, this is where to do it.

## prep_timeloop
This is the function where time is tracked. Whether time passes depends on whether the functions output 1 (time passes) of 0 (no time passes).
The time the player gets is set when the function is called in main.

## battle_mechanic
This is the function that manages combat and the victory point reward. First all traps apply, then the player's suprise attacks, then the opponent's attacks, and then the player's attacks. The opponent's attacks and player's attacks keep repeating, and attacks do atleast 1 damage (to prevent softlocking). The battle is interrupted and ends when one of the combetant's health values drops to 0.
It uses a lot of round() because python has a lot of rounding errors when floats are involved.

## hostility
This is where the functions for increasing hostility and increasing opponent stats based on hostility are found. These us a lot of round(), because python starts making rounding errors when floats are involved. If you want to change the difficulty scaling of the game, this is where to do it. Just be aware that small changes to the numbers can quickly make the game a lot harder.