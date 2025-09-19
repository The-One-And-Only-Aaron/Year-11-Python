class Fighter:  
    def _init_(self,name, starting_health,weapon, shield ):
        self.name = name
        self.health - starting_health
        self.weapon = weapon
        self.sheild = shield

def report(self):
    print(self.name+':'+' health; '+ str(self.health))

def random_attack(self):
    attack_power = random.randint(self.weapon/2, self.weapon*2)
    print('attack power; ', attack_power)
    return attack_power

def take_damage(self, damage):
    effective_damage = max(damage - self.shield, 0)  
    self.__health -= effective_damage
    print(f"{self.name} takes {effective_damage} damage! Remaining health: {self.__health}")  

def is_alive(self):
    return self.__health > 0  

you = Fighter('You', 100, 60, 20)
troll = Fighter('Troll', 200, 30, 10)

you.report()
troll.report()

while you.is_alive() and troll.is_alive():
    print("\nYou attack the troll!")
    troll.take_damage(you.random_attack())

    if not troll.is_alive():
        print("\nTroll has been defeated! You win!")
        break

    print("\nTroll attacks you!")
    you.take_damage(troll.random_attack())

    if not you.is_alive():
        print("\nYou have been defeated! Troll wins!")

