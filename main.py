import random
import numpy as np 

def snake_ladder():
    grid_size = int(input(f"Enter the grid size"))
    # if(grid_size < 1):
    #     print("Grid size has to be greater than 1")
    total = grid_size*grid_size
    dice_roll_hist_1 = np.zeros(100)
    dice_roll_hist_2 = np.zeros(100)
    dice_roll_hist_3 = np.zeros(100)
    dice_roll_hist_4 = np.zeros(100)
    position_hist_1 = np.zeros(100)
    position_hist_2 = np.zeros(100)
    position_hist_3 = np.zeros(100)
    position_hist_4 = np.zeros(100)
    i=1
    k=0
    l=0
    m=0
    n=0
    win_status_1 = 0
    win_status_2 = 0
    win_status_3 = 0
    win_status_4 = 0
    while(True) :
        
        input(f"Press Enter to roll dice Player{i}")
        roll = random.randint(1,6)
        print(roll)
        if(i == 1):
            print(k)
            dice_roll_hist_1[k] = roll
            print(dice_roll_hist_1[k])
            position_hist_1[k] =sum(dice_roll_hist_1) 
            print(position_hist_1[k])
            if(position_hist_1[k] >= total):
                win_status_1 = 1
                print(f"Dice roll histry player 1 : {dice_roll_hist_1} , Position History : {position_hist_1} , Win Status: {win_status_1}")  
                print(f"Dice roll histry player 2 : {dice_roll_hist_2} , Position History : {position_hist_2} , Win Status: {win_status_2}") 
                print(f"Dice roll histry player 3 : {dice_roll_hist_3} , Position History : {position_hist_3} , Win Status: {win_status_3}") 
                print(f"Dice roll histry player 4 : {dice_roll_hist_4} , Position History : {position_hist_4} , Win Status: {win_status_4}")
                return True
            k+=1
            # print(position_hist_1[len(position_hist_1) - 1])
            
            i+=1
            
        elif(i == 2):
            dice_roll_hist_2[l] = roll
            position_hist_2[l] = sum(dice_roll_hist_1) 
            if( position_hist_2[l] >= total):
                win_status_2 = 1
                print(f"Dice roll histry player 1 : {dice_roll_hist_1} , Position History : {position_hist_1} , Win Status: {win_status_1}")  
                print(f"Dice roll histry player 2 : {dice_roll_hist_2} , Position History : {position_hist_2} , Win Status: {win_status_2}") 
                print(f"Dice roll histry player 3 : {dice_roll_hist_3} , Position History : {position_hist_3} , Win Status: {win_status_3}") 
                print(f"Dice roll histry player 4 : {dice_roll_hist_4} , Position History : {position_hist_4} , Win Status: {win_status_4}")
                return True
            l+=1
            i+=1
            
        elif(i == 3):
            dice_roll_hist_3[m] = roll
            position_hist_3[m] = sum(dice_roll_hist_1)
            if(position_hist_3[m] >= total):
                win_status_3 = 1
                print(f"Dice roll histry player 1 : {dice_roll_hist_1} , Position History : {position_hist_1} , Win Status: {win_status_1}")  
                print(f"Dice roll histry player 2 : {dice_roll_hist_2} , Position History : {position_hist_2} , Win Status: {win_status_2}") 
                print(f"Dice roll histry player 3 : {dice_roll_hist_3} , Position History : {position_hist_3} , Win Status: {win_status_3}") 
                print(f"Dice roll histry player 4 : {dice_roll_hist_4} , Position History : {position_hist_4} , Win Status: {win_status_4}")
                return True
            m+=1
            i+=1
            
        elif(i == 4):
            dice_roll_hist_4[n] = roll
            position_hist_4[n] = sum(dice_roll_hist_1)
            if(position_hist_4[n] >= total):
                win_status_4 = 1
                print(f"Dice roll histry player 1 : {dice_roll_hist_1} , Position History : {position_hist_1} , Win Status: {win_status_1}")  
                print(f"Dice roll histry player 2 : {dice_roll_hist_2} , Position History : {position_hist_2} , Win Status: {win_status_2}") 
                print(f"Dice roll histry player 3 : {dice_roll_hist_3} , Position History : {position_hist_3} , Win Status: {win_status_3}") 
                print(f"Dice roll histry player 4 : {dice_roll_hist_4} , Position History : {position_hist_4} , Win Status: {win_status_4}")
                return True
            n+=1
            i=1
        
 
    
    
    
snake_ladder()    
    
    
    
    
    
