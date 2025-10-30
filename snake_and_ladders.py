# Input n--> length of board n**n
# For each player:
#    dice_roll history
#    position history
#    status

# No of players=4 fixed

import random

class Game:
    def __init__(self):
        self.boards=[]
        self.max_number_to_reach=1
        self.max_players= 4
        self.p1_dice_rolls=[]
        self.p2_dice_rolls=[]
        self.p3_dice_rolls=[]
        self.p4_dice_rolls=[]
        
        self.p1_positions=[]
        self.p2_positions=[]
        self.p3_positions=[]
        self.p4_positions=[]

        self.p1_status=0
        self.p2_status=0
        self.p3_status=0
        self.p4_status=0


    def get_user_input(self):
        n=input("Enter a number n, to make a baord of n*n length: ")
        return n

    def dice_roll(self):
        dice_value= random.randint(1,6)
        print(f"Dice rolled: {dice_value}")
        return dice_value
    
    def move_player(self,name,dice_rolls,positions):
        dice_val=self.dice_roll()
        dice_rolls.append(dice_val)
        if len(positions)==0:
            new_pos=dice_val
        else :
            new_pos= positions[len(positions)-1]+ dice_val
        if new_pos>self.max_number_to_reach:
            print(f"{self.max_number_to_reach - positions[len(positions)-1]} more required to win the game!!! ")
            if len(positions)>0:
                positions.append(positions[len(positions)-1])
        else :
            positions.append(new_pos)
        print(f"{name} moved to {new_pos}")
        return new_pos

    def play(self):
        n= self.get_user_input()
        self.max_number_to_reach= int(n)*int(n)
        print(f"Max number to reach for winning : {self.max_number_to_reach}")
        while True:
            #Player 1 starts the game
            input("Player1: Press Enter to roll the dice... ")
            p1_new_pos=self.move_player('Player1',self.p1_dice_rolls,self.p1_positions)
            if p1_new_pos== self.max_number_to_reach:
                print(f"Player 1 wins!!!")
                self.p1_status=1
 
               #print scoreboard
                print(f"Scoreboard after everyone rolled the dice.....")
                print("Player 1", self.p1_dice_rolls, self.p1_positions,self.p1_status)
                print("Player 2", self.p2_dice_rolls, self.p2_positions,self.p2_status)
                print("Player 3", self.p3_dice_rolls, self.p3_positions,self.p3_status)
                print("Player 4", self.p4_dice_rolls, self.p4_positions,self.p4_status)
                break

            input("Player2: Press Enter to roll the dice... ")
            p2_new_pos=self.move_player('Player2',self.p2_dice_rolls,self.p2_positions)
            if p2_new_pos== self.max_number_to_reach:
                print(f"Player 2 wins!!!")
                self.p2_status=1
                print(f"Scoreboard after everyone rolled the dice.....")
                print("Player 1", self.p1_dice_rolls, self.p1_positions,self.p1_status)
                print("Player 2", self.p2_dice_rolls, self.p2_positions,self.p2_status)
                print("Player 3", self.p3_dice_rolls, self.p3_positions,self.p3_status)
                print("Player 4", self.p4_dice_rolls, self.p4_positions,self.p4_status)
                break

            input("Player3: Press Enter to roll the dice... ")
            p3_new_pos=self.move_player('Player3',self.p3_dice_rolls,self.p3_positions)
            if p3_new_pos== self.max_number_to_reach:
                print(f"Player 3 wins!!!")
                self.p3_status=1
                print(f"Scoreboard after everyone rolled the dice.....")
                print("Player 1", self.p1_dice_rolls, self.p1_positions,self.p1_status)
                print("Player 2", self.p2_dice_rolls, self.p2_positions,self.p2_status)
                print("Player 3", self.p3_dice_rolls, self.p3_positions,self.p3_status)
                print("Player 4", self.p4_dice_rolls, self.p4_positions,self.p4_status)
                break

            input("Player4: Press Enter to roll the dice... ")
            p4_new_pos=self.move_player('Player4',self.p4_dice_rolls,self.p4_positions)
            if p4_new_pos== self.max_number_to_reach:
                print(f"Player 4 wins!!!")
                self.p4_status=1
                print(f"Scoreboard after everyone rolled the dice.....")
                print("Player 1", self.p1_dice_rolls, self.p1_positions,self.p1_status)
                print("Player 2", self.p2_dice_rolls, self.p2_positions,self.p2_status)
                print("Player 3", self.p3_dice_rolls, self.p3_positions,self.p3_status)
                print("Player 4", self.p4_dice_rolls, self.p4_positions,self.p4_status)
                break

            #print scoreboard
            print(f"Scoreboard after everyone rolled the dice.....")
            print("Player 1", self.p1_dice_rolls, self.p1_positions,self.p1_status)
            print("Player 2", self.p2_dice_rolls, self.p2_positions,self.p2_status)
            print("Player 3", self.p3_dice_rolls, self.p3_positions,self.p3_status)
            print("Player 4", self.p4_dice_rolls, self.p4_positions,self.p4_status)

#If running this file directly
if __name__=="__main__":
    game=Game()
    game.play()