class Character:

    def __init__(self, name, role, attack_power):
        self.name = name
        self.role = role
        self.attack_power = attack_power
        self.health = 100
        self.potions = 2

    def show_info(self):
        print("Name: " + self.name)
        print("Role: " + self.role)
        print(f"Health: {self.health} /100")
        print(f"Attack_power: {self.attack_power}")
        print(f"Potions: {self.potions}")

    def attack(self, target):
        if target.health == 0:
            print(f"Can't attack {target.name}, it has zero health")
        elif self.health == 0:
            print(f"Can't attack {target.name}, {self.name} has zero health")
        else:
            target.health -= self.attack_power
            if target.health < 0:
                target.health = 0
            print(f"{self.name} attacks {target.name}, {target.name}'s health: {target.health}")
            if target.health == 0:
                print(f"{target.name} was knocked out.")

    def use_potion(self):
        print(f"{self.name} Health: {self.health}, Potion count: {self.potions}.")
        if (self.health == 0 or self.health == 100 or self.potions == 0):
            print("A character who is knocked out, already at full health, or out of potions cannot use one.")
        else:
            self.potions -= 1
            self.health += 25
            if self.health > 100:
                self.health = 100
        print(f"{self.name} Health: {self.health}, Potion count: {self.potions}.")

    def train(self):
        if self.health == 0:
            print("Need to rest before training")
        else:
            self.attack_power += 5
            if self.attack_power > 50:
                self.attack_power = 50
        print(f"{self.name} Attack power: {self.attack_power}")

    def rest(self):
        self.health += 30
        if self.health > 100:
            self.health = 100
        print(f"{self.name} Health: {self.health}/100")

    def change_name(self, new_name):
        temporary_name = new_name.strip()
        if temporary_name == "":
            print("Can't use this name")
        else:
            self.name = temporary_name

    def change_role(self, new_role):
        temperary_role = new_role
        temperary_role = temperary_role.strip()
        temperary_role = temperary_role.lower()
        if temperary_role == "warrior" or temperary_role == "mage" or temperary_role == "archer":
            self.role = temperary_role
        else:
            print("error")

    def change_attack_power(self, new_power):
        if new_power > 0 and new_power <= 50:
            self.attack_power = new_power
        else:
            print("error")