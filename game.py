from core.goblin import Goblin
from core.orc import Orc
from core.player import Player
import random

class Game:
    def show_menu(self):
        choees = input("to fait pres -f- to exit pres -e-")
        if choees == "f":
            print("stert fait")
            return True
        else:
            print("bayyyyyyy")
            return False

    def start(self):
        self.show_menu()

    
    def create_player(self):
        player1 = Player("yechiel")
        return player1   

    def choose_random_monster(self):
        mon = [Goblin,Orc]
        a = random.randint(0,1)
        monster = mon[a]("joo")
        return monster
    
    def battle(self,player, monster):
        player.speed += self.roll_dice(6)
        monster.speed += self.roll_dice(6)
        if player.speed >= monster.speed:
            player.speed += self.roll_dice(20)
            if player.speed > monster.armor_rating:
                player.power += self.roll_dice(6)
                monster.hp -= player.power
                if monster.hp <=0:
                    print("monster ded")
        else:
            monster.speed += self.roll_dice(20)
            


    battle(create_player(),choose_random_monster())
    

g = Game()        




        

    def roll_dice(self,sides):
        rezolt = random.randint(1,sides)
        return rezolt
    
   
   







    
        
        