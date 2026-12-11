# In this script you can write your code.
# Start by writing all the functions.
# In the last part after if __name__ == "__main__": you can call the functions to play your game.
# If you run `uv run python tic_tac_toe.py` in the command line the game will start. Try it out! ;)


# ----------------------------------
# Tic-Tac-Toe Game
# For Beginner
# Players enter numbers 1-9
# ----------------------------------


# Show players which number matches each square
def show_position_guide():

    print("\nBoard Positions")
    print("---------------")
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")
    print()


# Display the current board
def display_board(board):

    print()
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print()


# Get a player's move
def player_move(board, current_player):

    while True:

        try:
            choice = int(
                input(f"Player {current_player}, choose a square (1-9): ")
            )

            # Check if the number is valid
            if choice < 1 or choice > 9:
                print("Please enter a number between 1 and 9.")
                continue

            # Convert player choice (1-9)
            # to list position (0-8)
            position = choice - 1

            # Check if the square is already used
            if board[position] != " ":
                print("That square is already taken.")
                continue

            # Place X or O
            board[position] = current_player
            break

        except ValueError:
            print("Invalid input. Please enter a number.")


# Check for a winner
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

    for combo in winning_combinations:

        a, b, c = combo

        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    return None


# Play one complete game
def play_game():

    # Create a new empty board
    board = [" " for _ in range(9)]

    # Show players which numbers to use
    show_position_guide()

    current_player = "X"

    for turn in range(9):

        display_board(board)

        player_move(board, current_player)

        winner = check_winner(board)

        if winner:

            display_board(board)

            print()
            print(f"🎉 Congratulations! Player {winner} wins!")
            return

        # Switch players
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

    # If all 9 turns are used and nobody wins
    display_board(board)

    print()
    print("🤝 It's a draw!")


# ----------------------------------
# Program Starts Here
# ----------------------------------

if __name__ == "__main__":

    print("=" * 40)
    print("Welcome to a new round of Tic-Tac-Toe!")
    print("=" * 40)

    play_again = "yes"

    while play_again.lower() == "yes":

        play_game()

        while True:

            play_again = input(
                "\nWould you like to start again? (yes/no): "
            ).lower()

            if play_again in ["y", "n"]:
                break

            print("Please enter 'y' or 'n'.")

    print("\nThanks for playing Tic-Tac-Toe! 👋")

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
