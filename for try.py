from game_info import board, board_matrix, past_move, potential_moves
import os


#create and activate main
#create a board
#promotive move
#check winner
#declare winner

def main():
    number = 1
    while True:
        if number % 2 == 0:
            player = "O"
        else:
            player = "X"
        new_board = draw_board(board_matrix, board)
        print(new_board)
        promp_move(board_matrix, potential_moves, past_move, player)
        winner = check_winner(player)
        number += 1
        if winner or number == 9:
            declare_winner(winner)
            return


def draw_board(board_matrix, board):
    os.system("cls" if os.name == "nt" else "clear")
    new_board = ""
    idx = 0
    for char in board:
        if char.isdigit():
            char = board_matrix[idx]
            idx += 1
        new_board += char
    return new_board

def promp_move(board_matrix, potential_moves, past_move, player):
    while True:
        choice = input(f"Enter a digit {player} :")
        if choice not in potential_moves:
            print("Invalid choice try again!!!")
        elif choice in past_move:
            print("This space already taken")
        else:
            move = potential_moves[choice]
            board_matrix[move] = player
            past_move.append(choice)
            break
        
def check_winner(player):
    while True:
        for i in range(3):
            if board_matrix[i] == board_matrix[i+3] == board_matrix[i+6]:
                return player
        for i in range(0, 7, 3):
            if board_matrix[i] == board_matrix[i+1] == board_matrix[i+2]:
                return player
        if board_matrix[0] == board_matrix[4] == board_matrix[8]:
            return player
        if board_matrix[2] == board_matrix[4] ==  board_matrix[6]:
            return player
        return False

def declare_winner(winner):
    if winner:
        print(f"Congratulation {winner}: Youn did it")
    else:
        print("Two of you played well: it's tie....")
        

main()