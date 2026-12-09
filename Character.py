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
        print("Health: " + self.health + "/100")
        print("Attack_power: " + self.attack_power)
        print("Potions: " + self.potions)

    def attack(self, target):
        if target.health == 0:
            print(f"Can't attack {target}, it has zero health")
        else:
            target.health -= self.attack_power
            if target.health < 0:
                target.health = 0
        print(f"{self.name} attacks {target}, {target}'s health: {target.health}")
        if target.health == 0:
            print(f"{target} was knocked out.")