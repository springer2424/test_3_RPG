import random
class Goblin:
    def __init__(self,name):
        self.name = name
        self.hp = 0
        self.type = "goblin"
        self.speed = 0
        self.power = 0
        self.armor_rating = 1
        self.weapon = ""

    def manig_hp(self):
        self.hp += 20

    def speed_m(self):
        a = random.randint(5,10)
        self.speed += a

    def power_m(self):
        b = random.randint(5,10)
        self.power += b

    def weapon_m(self):
        weap = ["cnaif","sord","garzen"]
        a = random.randint(0,2)
        self.weapon = weap[a]


    def speak(self):
        print(f"the {self.type} {self.name} hhhh")     

    def attack(self):
        t = random.randint(1,20)
        self.speed += t
