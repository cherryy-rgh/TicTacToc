This program is made in python with basic operations on list and simple logics for the mechanics of a simple game Tic-Tac-Toe. 
Made with 4 sub files named "main.py", "moves.py", "result.py", "global_variables.py". Which is a try from me to make this program more modular and easy to manage.
Here for computer's move I have used random module means that the moves of computer are not only random but also is illogical for many of the times. 

moves.py->
This file contain all the logic and function for the turn and moves of both player and computer. user move is decided as per the  input got from user and for 
computer turn it used random module. It handles all the errors and changes in the main game interface made by the moves.

result.py->
This file contain the core logic to decide who is the winner of the game by simple if-elif-else blocks and display the message about the user's result.

global_variables.py->
This file contains all the variables that are needed throughout the session of running. To use and edit the variables every other file needs to import this file. 

main.py->
This file is the bone or structure of the program which integrate all the others in one place and make them in use as per the requirement. 
It controls the main flow of the program and the execution of the program.

Thanks!
