import global_variables as g
import moves as m

def draw_board():
    print(f"{g.elements[0]} | {g.elements[1]} | {g.elements[2]}")
    print("---------")
    print(f"{g.elements[3]} | {g.elements[4]} | {g.elements[5]}")
    print("---------")
    print(f"{g.elements[6]} | {g.elements[7]} | {g.elements[8]}")

while g.running:
    draw_board()

    move=m.user_move()

    move=m.computer_move()

    if " " not in g.elements:
        draw_board()
        g.running=False
    

    
    

    
    
        






