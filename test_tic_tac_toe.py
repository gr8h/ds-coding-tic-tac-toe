# Quick checks for the game logic. Run with: uv run python test_tic_tac_toe.py
from tic_tac_toe import is_draw, is_winner

assert is_winner(list("XXX456789"), "X")  # top row
assert is_winner(list("O23O56O89"), "O")  # left column
assert is_winner(list("X234X678X"), "X")  # diagonal
assert not is_winner(list("XXO456789"), "X")
assert is_draw(list("XOXXOOOXX"))
assert not is_draw(list("XOXXOOOX9"))
print("All checks passed.")
