import random
import chess


def evaluate_board(board):
  if board.is_checkmate():
    return -9999 if board.turn == chess.WHITE else 9999
  if board.is_stalemate() or board.is_insufficient_material():
    return 0

  piece_values = {
      chess.PAWN: 100,
      chess.KNIGHT: 320,
      chess.BISHOP: 330,
      chess.ROOK: 500,
      chess.QUEEN: 900,
      chess.KING: 0,
  }
  score = 0
  for square in chess.SQUARES:
    piece = board.piece_at(square)
    if piece:
      val = piece_values.get(piece.piece_type, 0)
      score += val if piece.color == chess.WHITE else -val
  return score


def alphabeta(board, depth, alpha, beta, maximizing_player):
  if depth == 0 or board.is_game_over():
    return evaluate_board(board)

  if maximizing_player:
    max_eval = -float("inf")
    for move in board.legal_moves:
      board.push(move)
      evaluation = alphabeta(board, depth - 1, alpha, beta, False)
      board.pop()
      max_eval = max(max_eval, evaluation)
      alpha = max(alpha, evaluation)
      if beta <= alpha:
        break
    return max_eval
  else:
    min_eval = float("inf")
    for move in board.legal_moves:
      board.push(move)
      evaluation = alphabeta(board, depth - 1, alpha, beta, True)
      board.pop()
      min_eval = min(min_eval, evaluation)
      beta = min(beta, evaluation)
      if beta <= alpha:
        break
    return min_eval


def get_best_move(board, depth):
  best_move = None
  best_value = -float("inf") if board.turn == chess.WHITE else float("inf")
  alpha = -float("inf")
  beta = float("inf")

  for move in board.legal_moves:
    board.push(move)
    board_value = alphabeta(
        board, depth - 1, alpha, beta, board.turn == chess.BLACK
    )
    board.pop()

    if board.turn == chess.WHITE:
      if board_value > best_value:
        best_value = board_value
        best_move = move
      alpha = max(alpha, best_value)
    else:
      if board_value < best_value:
        best_value = board_value
        best_move = move
      beta = min(beta, best_value)
  return best_move


board = chess.Board()
print("Yasal hamleler:", list(board.legal_moves))

best_move = get_best_move(board, depth=3)
if best_move:
  board.push(best_move)
  print("Botun hamlesi:", best_move)
  print(board)
