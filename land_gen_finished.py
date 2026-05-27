#Cody Sperling


import os
import numpy
import random
import time
import sys


#initializing array
size = 33
map_gen = numpy.full((size,size),0)




#print function used to see if the numbers changed
def print_matrix(map_gen):
    os.system("cls")
    for i in range(len(map_gen)):
        for p in range(len(map_gen[i])):
            print(map_gen[i][p],end="")
        print()



#main print function
def color_print_matrix(map_gen):

    print("\033[33A",end="\r")
    for row in range(len(map_gen)):
        for column in range(len(map_gen[row])):


#If number in box is less equal of less then 10 print water
            if map_gen[row][column] <= 35:
                print("\033[36;44m~", end="\033[0m")

#if 11-20 print sand
            elif map_gen[row][column] <= 55:
                print("\033[48;5;208m.", end="\033[0m")

#if 20-80 print grass
            elif map_gen[row][column] <= 80:
                print("\033[32;42m.", end="\033[0m")

#if bigger then 80 print mountain
            elif map_gen[row][column] > 80:
                print("\033[30;47m^", end="\033[0m")
            

        print()




def x(top_left_row,top_left_column,top_right_row,top_right_column,bottom_left_row,bottom_left_column,bottom_right_row,bottom_right_column,map_gen,depth,magnitude):

#edge case is when depth of everything filled in is reached
    if depth == 5:
        return




#x step - set middle


    middle_offset = random.randint(-(magnitude**(4-depth)),magnitude ** (4-depth))


    if map_gen[(bottom_left_row+top_left_row)//2][(top_right_column+top_left_column)//2] == 0:

        map_gen[(bottom_left_row+top_left_row)//2][(top_right_column+top_left_column)//2] = ((map_gen[top_left_row][top_left_column] + map_gen[bottom_left_row][bottom_left_column] + map_gen[top_right_row][top_right_column] + map_gen[bottom_right_row][bottom_right_column]) / 4) + middle_offset


    #+ step - set middle corners     


#middle left


    middle_left_offset = random.randint(-(magnitude**(4-depth)),magnitude ** (4-depth))

    if map_gen[(top_left_row+bottom_left_row)//2][top_left_column] == 0:
        map_gen[(top_left_row+bottom_left_row)//2][top_left_column] = ((map_gen[(bottom_left_row+top_left_row)//2][(top_right_column+top_left_column)//2] + map_gen[top_left_row][top_left_column] + map_gen[bottom_left_row][bottom_left_column]) / 3) + middle_left_offset


#middle upper


    middle_upper_offset = random.randint(-(magnitude**(4-depth)),magnitude ** (4-depth))

    if map_gen[top_left_row][(top_left_column+top_right_column)//2] == 0:
        map_gen[top_left_row][(top_left_column+top_right_column)//2] = ((map_gen[(bottom_left_row+top_left_row)//2][(top_right_column+top_left_column)//2] + map_gen[top_left_row][top_left_column] + map_gen[top_right_row][top_right_column]) / 3) + middle_upper_offset


#bottom middle

    middle_bottom_offset = random.randint(-(magnitude**(4-depth)),magnitude ** (4-depth))

    if map_gen[bottom_left_row][(top_left_column+top_right_column) // 2] == 0:
        map_gen[bottom_left_row][(top_left_column+top_right_column) // 2] = ((map_gen[(bottom_left_row+top_left_row)//2][(top_right_column+top_left_column)//2] + map_gen[bottom_left_row][bottom_left_column] + map_gen[bottom_right_row][bottom_right_column]) / 3) + middle_bottom_offset

#right middle



    middle_right_offset = random.randint(-(magnitude**(4-depth)),magnitude ** (4-depth))

    if map_gen[(top_left_row+bottom_left_row)//2][top_right_column] == 0:
        map_gen[(top_left_row+bottom_left_row)//2][top_right_column] = ((map_gen[(bottom_left_row+top_left_row)//2][(top_right_column+top_left_column)//2] + map_gen[top_right_row][top_right_column] + map_gen[bottom_right_row][bottom_right_column]) / 3) + middle_right_offset


#call to print function
    color_print_matrix(map_gen)




    time.sleep(.1)


 

#top left recursive call

    x(top_left_row,top_left_column,top_right_row,(top_right_column+top_left_column)//2,(bottom_left_row+top_left_row)//2,bottom_left_column,(bottom_right_row+top_right_row)//2,(bottom_right_column+top_left_column)//2,map_gen,depth+1,magnitude)

#upper right recursive call
    x(top_left_row,(top_left_column+top_right_column)//2,top_right_row,top_right_column,(top_left_row+bottom_left_row)//2,(bottom_left_column+top_right_column)//2,(top_left_row+bottom_left_row)//2,top_right_column,map_gen,depth+1,magnitude)


#lower left recursive call

    x((top_left_row+bottom_left_row)//2,top_left_column,(top_left_row+bottom_left_row)//2,(top_right_column+top_left_column)//2,bottom_left_row,bottom_left_column,bottom_right_row,(top_right_column+top_left_column)//2,map_gen,depth+1,magnitude)


#lower right recursive call
    x((top_left_row+bottom_left_row)//2,(top_left_column+top_right_column)//2,(top_left_row+bottom_left_column)//2,top_right_column,bottom_left_row,(top_left_column+top_right_column)//2,bottom_right_row,bottom_right_column,map_gen,depth+1,magnitude)



#main



#checks if system arguments is either 2 or 1 and sets variables accordingly
if len(sys.argv) == 3:
    magnitude = int(sys.argv[2])
    seed = int(sys.argv[1])
    random.seed(seed)
elif len(sys.argv) == 2:
    magnitude = int(sys.argv[1])

else:
    magnitude = 1


#sets initial corners
map_gen[0][0] = random.randint(1,100)
map_gen[0][32] = random.randint(1,100)
map_gen[32][0] = random.randint(1,100)
map_gen[32][32] = random.randint(1,100)



#original call in progran
os.system("cls")
x(0,0,0,32,32,0,32,32,map_gen,0,magnitude)
