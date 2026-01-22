class Hero:
    def __init__(self,name, health):
        self.name = name
        self.health = health
        
    def info(self):
        print(f"{self.name} has {self.health} HP")
        
class Archer(Hero):
    def attack(self):
        print(f"{self.name} shoot an Arrow")
        
class Swordman(Hero):
    def attack(self):
        print(f"{self.name} slashed with sword")
        
archer = Archer("Legolas" , 100)
swordman = Swordman("Aragorn" , 120)

heros = [archer , swordman]

for hero in heros:
    hero.info()
    hero.attack()
    
