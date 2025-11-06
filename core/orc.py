import random
class Orc:
    def __init__(self,name):
        self.name = name
        self.hp = 0
        self.type = "orc"
        self.speed = 0
        self.power = 0
        self.armor_rating = 0
        self.weapon = ""

    def manig_hp(self):
        self.hp += 50

    def speed_m(self):
        a = random.randint(0,5)
        self.speed += a

    def power_m(self):
        b = random.randint(10,15)
        self.power += b

    def armor_rating_m(self):
        b = random.randint(2,8)
        self.armor_rating += b    

    def weapon_m(self):
        weap = ["cnaif","sord","garzen"]
        a = random.randint(0,2)
        self.weapon = weap[a]


    def speak(self):
        print(f"the {self.type} {self.name} hhhh")     

    def attack(self):
        t = random.randint(1,20)
        self.speed += t