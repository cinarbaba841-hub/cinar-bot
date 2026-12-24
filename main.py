import chess
import random

board = chess.Board()
print(
    "Yasal hamleler:", list(board.legal_moves)
)
random_move = random.choice(list(board.legal_moves))
board.push(random_move)
print("Botun hamlesi:", random_move)
print(board)
