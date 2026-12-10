# Command-line Tic-Tac-Toe for two players.
# Run it with: uv run python tic_tac_toe.py
#
# The board is a list of 9 strings. A free square holds its own number
# ("1".."9"); a taken square holds "X" or "O".

# The 8 ways to get three in a row, as board indexes (0-8).
WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]


# Step 2: Display the board
def display_board(board):
    """Print the 3x3 board. Call with the board list, e.g. display_board(board)."""
    print()
    for row in range(3):
        print(" | ".join(board[row * 3 : row * 3 + 3]))
        if row < 2:
            print("--+---+--")
    print()


# Step 3: Choose a symbol
def choose_symbols():
    """Ask player 1 for X or O. Return (player1_symbol, player2_symbol)."""
    symbol = input("Player 1, choose X or O: ").strip().upper()
    while symbol not in ("X", "O"):
        symbol = input("Please type X or O: ").strip().upper()
    return (symbol, "O" if symbol == "X" else "X")


# Step 4: Ask for player input
def ask_move(board, symbol):
    """Ask the player using `symbol` for a free square 1-9. Return its index 0-8."""
    while True:
        choice = input(f"Player {symbol}, pick a square (1-9): ").strip()
        # Free squares still hold their number, so this also rejects taken squares.
        if choice.isdigit() and choice in board:
            return int(choice) - 1
        print("That square is invalid or already taken. Try again.")


# Step 5: Check for winner
def is_winner(board, symbol):
    """Return True if `symbol` fills any of the 8 winning lines."""
    return any(all(board[i] == symbol for i in line) for line in WIN_LINES)


# Step 6: Check for draw
def is_draw(board):
    """Return True if every square is taken. Check for a winner first."""
    return all(square in ("X", "O") for square in board)


def is_game_over(board, symbol):
    """If `symbol` just won or the board is full, show the result and return True."""
    if not (is_winner(board, symbol) or is_draw(board)):
        return False
    display_board(board)
    print(f"Player {symbol} wins!" if is_winner(board, symbol) else "It's a draw!")
    return True


# Step 1: The main game loop
def play_game():
    """Play one round on an empty board until someone wins or it is a draw."""
    board = [str(number) for number in range(1, 10)]
    players = choose_symbols()
    turn = 0
    while True:
        display_board(board)
        symbol = players[turn % 2]  # modulo switches between player 1 and 2
        board[ask_move(board, symbol)] = symbol
        if is_game_over(board, symbol):
            break
        turn += 1


# Tic-tac-toe game
if __name__ == "__main__":
    # Start a new round of Tic-tac-toe
    print("Welcome to a new round of Tic-Tac-Toe!")
    play_game()
