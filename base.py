class Base:
    def __init__(self, treasure, metals, plants, victory_points, trap_lvl, surprise_attacks):
        self.treasure = treasure
        self.metals = metals
        self.plants = plants
        self.victory_points = victory_points
        self.trap_lvl = trap_lvl
        self.surprise_attacks = surprise_attacks
    
    def print_resources(self):
        stat_text = (
            f"treasure is {self.treasure}\n"
            f"metals is {self.metals}\n"
            f"plants is {self.plants}\n"
            f"victory points is {self.victory_points}"
        )
        print(stat_text)

    def print_stats(self):
        stat_text = (
            f"trap lvl is {self.trap_lvl}\n"
            f"surprise_attacks is {self.surprise_attacks}"
        )
        print(stat_text)

base = Base(20, 20, 20, 0, 0, 0)

