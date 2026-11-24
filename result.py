import global_variables as g

def checkResult(space,player):
    if (space[0]!=" ") and (space[0]==space[1]==space[2]):
        g.draw_board()
        print(f"{player} wins")

    elif (space[3]!=" ") and (space[3]==space[4]==space[5]):
        g.draw_board()
        print(f"{player} wins")

    elif (space[6]!=" ") and (space[6]==space[7]==space[8]):
        g.draw_board()
        print(f"{player} wins")

    elif (space[0]!=" ") and (space[3]==space[6]==space[0]):
        g.draw_board()
        print(f"{player} wins")

    elif (space[1]!=" ") and (space[1]==space[4]==space[7]):
        g.draw_board()
        print(f"{player} wins")

    elif (space[2]!=" ") and (space[2]==space[5]==space[8]):
        g.draw_board()
        print(f"{player} wins")

    elif (space[0]!=" ") and (space[0]==space[4]==space[8]):
        g.draw_board()
        print(f"{player} wins")

    elif (space[2]!=" ") and (space[2]==space[4]==space[6]):
        g.draw_board()
        print(f"{player} wins")

    elif " " not in space:
        print("Draw")
    else:
        return g.running

    g.running=False
    return g.running