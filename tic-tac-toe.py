from game_info import board_matrix, board, potential_moves, past_move
import os

#Draw a board
#Promt player for input
#Redraw the game
#check for the end of the game
#Loop through th 3 previuos steps
#Declare the winner and end the game

def main():
    number = 1
    while True:
        if number % 2 == 0:
            player = "0"
        else:
            player = "X"
        new_board = draw_board(board,board_matrix)
        print(new_board)
        prompt_move(board_matrix, potential_moves, player, past_move)  
        winner = check_for_winner(board_matrix, player)
        if winner or number == 9:
            declare_winner(winner)
            return
        number += 1 

def draw_board(board, board_matrix):
    os.system("cls" if os.name =="nt" else "clear")
    new_board = ""
    idx = 0
    for char in board:
        if char.isdigit(): 
            char = board_matrix[idx]
            idx += 1
        new_board += char
    return new_board         

def prompt_move(board_matrix, potential_moves, player, past_move):
    while True:
        choice = input(f"Etner a digit {player} pick and drag: ")
        if choice not in potential_moves:
            print("Please enter valid choice:")
        elif choice in past_move:
            print("This space has already taken !!!")
        else:
            move = potential_moves[choice] 
            board_matrix[move] = player    
            past_move.append(choice)     
            break         

def check_for_winner(board_matrix, player):
    for i in range(3):
        if board_matrix[i] == board_matrix[i+3] == board_matrix[i+6]:
            return player
    for i in range(0, 7, 3):
        if board_matrix[i] == board_matrix[i+1] == board_matrix[i+2]:
            return player
    if board_matrix[0] == board_matrix[4] == board_matrix[8]:
        return player 
    if board_matrix[2] == board_matrix[4] == board_matrix[6]:
        return player
    return False

def declare_winner(winner):
    if winner:
        print(f"Congratulation {winner}: You did well")
    else:
        print("Both of you played well: it's tie!!!")
        
    



main()


















##print(potential_moves)
#print(board)
#print(board_matrix)