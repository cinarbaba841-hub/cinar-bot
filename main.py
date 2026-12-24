import chess
import random

board = chess.Board()
print(
    "Yasal hamleler:", list(board.legal_moves)
)
