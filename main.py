import global_variables as g
import moves as m
import result as r

while g.running:
    g.draw_board()

    move=m.user_move()
    r.checkResult(g.elements,'User')
    if g.running==False:
        break
    
    move=m.computer_move()
    r.checkResult(g.elements,"Computer")
    if g.running==False:
        break
 
    
    
        






