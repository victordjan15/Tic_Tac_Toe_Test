# In this script you can write your code.
# Start by writing all the functions.
# In the last part after if __name__ == "__main__": you can call the functions to play your game.
# If you run `uv run python tic_tac_toe.py` in the command line the game will start. Try it out! ;)


#Creating a 9-sqr board stored in a list called board:
board = [" " for _ in range(9)]

# Function for ... (displaying the board)
def display_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print()

#display commands
    #display_board(board)
    #player_move(board)
    #display_board(board)

# Function for... (get players's move and select a position)
def player_move(board, current_player):
    while True:

        try:
            position = int(
                input(f"Player {current_player}, choose a position (0-8): ")
            )

            if position < 0 or position > 8:
                print("Please enter a number between 0 and 8.")
                continue

            if board[position] != " ":
                print("That square is already taken.")
                continue

            board[position] = current_player
            break

        except ValueError:
            print("Invalid input. Please enter a number.")

# Function for ... (Checking for a winner)
def check_winner(board):
    winning_combinations = [
        [0, 1, 2],  # Top row
        [3, 4, 5],  # Middle row
        [6, 7, 8],  # Bottom row
        [0, 3, 6],  # Left column
        [1, 4, 7],  # Middle column
        [2, 5, 8],  # Right column
        [0, 4, 8],  # Diagonal
        [2, 4, 6]   # Diagonal
    ]
# Loop for checking for the winner based on combinations of three X's or three O's in a row, column, or diagonalcl
    for combo in winning_combinations:
        a, b, c = combo
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    return None

# Starting Player
current_player = "X"

# Main game loop
for main in range(9):

    display_board(board)

    player_move(board, current_player)

    winner = check_winner(board)

    if winner:
        display_board(board)
        print(f"🎉 Player {winner} wins!")
        break

    # Switch players
    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"

else:
    display_board(board)
    print("It is a draw!")




# Tic-tac-toe game
if __name__ == "__main__":
    # Start a new round of Tic-tac-toe
    print("Welcome to a new round of Tic-Tac-Toe!")


# Test if-condition for current_player
   # if board[position] == " ":
    #    board[position] = current_player
    #else:
    #    print("That square is already taken.")

# Function for ... (Alternating Between X and O)
#def player_move(board, current_player):
    #position = int(input(f"Player {current_player}, choose a position (0-8): "))

#for turn in range(9):
   # display_board(board)

   # if player_move(board, current_player):

        # Switch player
   #     if current_player == "X":
    #       current_player = "O"
   #     else:
    # current_player = "X"

# Check first if the Square is empty before inputting the selection
    #if board[position] == " ":
     #   board[position] = "X"
    #else:
      #  print("That square is already taken.")
