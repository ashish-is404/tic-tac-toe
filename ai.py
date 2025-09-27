import math

PLAYER = "X"
AI = "O"

def get_winner(board):
    for r in range(3):
        if board[r][0] == board[r][1] == board[r][2] != " ":
            return board[r][0]
    for c in range(3):
        if board[0][c] == board[1][c] == board[2][c] != " ":
            return board[0][c]
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]
    return None

def compute_win_line(board):
    from ui import cell_rect
    for r in range(3):
        if board[r][0] == board[r][1] == board[r][2] != " ":
            return cell_rect(r, 0).center, cell_rect(r, 2).center
    for c in range(3):
        if board[0][c] == board[1][c] == board[2][c] != " ":
            return cell_rect(0, c).center, cell_rect(2, c).center
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return cell_rect(0, 0).center, cell_rect(2, 2).center
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return cell_rect(0, 2).center, cell_rect(2, 0).center
    return None

def is_draw(board):
    return all(board[r][c] != " " for r in range(3) for c in range(3))

def minimax(board, depth, is_ai_turn):
    res = get_winner(board)
    if res == AI: return 1
    if res == PLAYER: return -1
    if is_draw(board): return 0

    if is_ai_turn:
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = AI
                    val = minimax(board, depth+1, False)
                    board[i][j] = " "
                    best = max(best, val)
        return best
    else:
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = PLAYER
                    val = minimax(board, depth+1, True)
                    board[i][j] = " "
                    best = min(best, val)
        return best

def best_move(board):
    best_score = -math.inf
    move = None
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = AI
                score = minimax(board, 0, False)
                board[i][j] = " "
                if score > best_score:
                    best_score = score
                    move = (i, j)
    return move
