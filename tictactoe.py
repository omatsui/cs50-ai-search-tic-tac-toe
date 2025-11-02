"""
Tic Tac Toe Player
"""

import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """

    if all(all(cell == EMPTY for cell in line) for line in board):  # If board is empty then X gets the first move
        return X
    else: # Else count how many Xs and Os are on board and decide who should move
        X_count = 0
        O_count = 0
        for line in board:
            for cell in line:
                if cell == X:
                    X_count += 1
                if cell == O:
                    O_count += 1
        if X_count > O_count:
            return O
        else:
            return X


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    actions = []
    for i, line in enumerate(board): # Find all empty cells
        for j, cell in enumerate(line):
            if cell == EMPTY:
                actions.append((i, j))
    
    return actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    i = action[0]
    j = action[1]

    updated_board = copy.deepcopy(board)

    if updated_board[i][j] != EMPTY: # Return exception if cell is already filled
        raise Exception("Invalid move") 
    
    if player(board) == X:
        updated_board[i][j] = X
    else:
        updated_board[i][j] = O
    return updated_board


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for line in board: # Check for winner by building a horizontal line 
        if all(cell == X for cell in line):
            return X
        if all(cell == O for cell in line):
            return O
    
    rows = len(board)
    cols = len(board[0])
    for col in range(cols): # Check for winner by building a vertical line
        if all(board[row][col] == X for row in range(rows)):
            return X
        elif all(board[row][col] == O for row in range(rows)):
            return O

    # Check for winner by building a diagonal line    
    if board[0][0] == X and board[1][1] == X and board[2][2] == X:
        return X
    if board[2][0] == X and board[1][1] == X and board[0][2] == X:
        return X
    
    if board[0][0] == O and board[1][1] == O and board[2][2] == O:
        return O
    if board[2][0] == O and board[1][1] == O and board[0][2] == O:
        return O
    
    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if actions(board) == [] or winner(board) != None:
        return True
    else:
        return False


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if winner(board) == X:
        return 1
    elif winner(board) == O:
        return -1
    else:
        return 0


def MaxValue(board, alpha=float("-inf"), beta=float("inf")):
    """
    Computes the maximum utility value achievable from the given board state.
    This function represents the turn of player X (the maximizing player).
    """
    
    v = float("-inf")

    if terminal(board):
        return utility(board), None
    
    best_action = None
    for action in actions(board):
        # Compute the value that the minimizing player (O) would return
        min_value, a = MinValue(result(board, action), alpha, beta)
        if min_value > v:
            v = min_value
            best_action = action
    
        alpha = max(alpha, v) # Alpha-Beta pruning: stop if current value is already too high
        if v >= beta:
            break
    
    return v, best_action

def MinValue(board, alpha=float("-inf"), beta=float("inf")):
    """
    Computes the minimum utility value achievable from the given board state.
    This function represents the turn of player O (the minimizing player).
    """
    
    v = float("inf")

    if terminal(board):
        return utility(board), None
    
    best_action = None
    for action in actions(board):
        # Compute the value that the maximizing player (X) would return
        max_value, a = MaxValue(result(board, action), alpha, beta)
        if max_value < v:
            v = max_value
            best_action = action
    
        beta = min(beta, v) # Alpha-Beta pruning: stop if current value is already too low
        if v <= alpha:
            break

    return v, best_action

def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board) == True:
        return None
    
    player_turn = player(board)

    if player_turn == X:
        return MaxValue(board)[1]
    else:
        return MinValue(board)[1]
    
