import random
import global_variables as g

def user_move():
    try:
        if " " not in g.elements:
            g.running=False
            return g.running
        move=int(input("Enter your move position(1-9): "))-1
        while g.elements[move]!=' ' or move<0 or move>8:
            move=int(input("Enter your move position(1-9): "))-1
        g.elements[move]='X' 
    except:
        print("error")


def computer_move():
    try:
        if " " not in g.elements:
                g.running=False
                return g.running
        move=random.randint(0,8) 
        while g.elements[move]!=' ':
            move=random.randint(0,8)
        g.elements[move]='O' 
    except :
        print("error")

    
    
