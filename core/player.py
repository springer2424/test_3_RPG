import random
class Player:
    def __init__(self,name):
        self.name = name
        self.hp = 0
        self.speed = 0
        self.power = 0
        self.armor_rating = 0
        self.profession = ""
        
    
    def manig_hp(self):
        self.hp += 50

    def speed_m(self):
        a = random.randint(5,10)
        self.speed += a

    def power_m(self):
        b = random.randint(5,10)
        self.power += b
    
    def armor_rating_m(self):
        b = random.randint(5,15)
        self.armor_rating += b

    def profession_m(self):
        pro = ["dr","faiter"]
        b = random.randint(0,1)
        self.profession = pro[b]
        if b == 0:
            self.hp += 10
        else:
            self.power += 2
    
    def speak(self):
        print(f"my name is {self.name}and i wll kil you")

    def attack(self):
        t = random.randint(1,20)
        self.speed += t
        
    
