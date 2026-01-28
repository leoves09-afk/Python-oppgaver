class Character:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
    
    def take_damage(self, amount):
        self.hp -= amount
    
    def is_alive(self):
        return self.hp > 0


# Test program
char1 = Character("Hero", 30)
char2 = Character("Enemy", 20)

for round_num in range(1, 4):
    char2.take_damage(10)
    print(f"Round {round_num}: {char1.name} attacks {char2.name}")
    print(f"  {char2.name} HP: {char2.hp}")
    print(f"  {char2.name} is alive: {char2.is_alive()}")
    print()
