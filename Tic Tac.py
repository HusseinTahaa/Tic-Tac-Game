def print_board(board):
    print()
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("--+---+--")
    print()


def check_winner(board):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    if " " not in board:
        return "Draw"
    return None


def minimax(board, is_maximizing, computer_marker, player_marker):
    result = check_winner(board)
    if result == computer_marker:
        return 1
    if result == player_marker:
        return -1
    if result == "Draw":
        return 0

    if is_maximizing:
        best = -100
        for i in range(9):
            if board[i] == " ":
                board[i] = computer_marker
                score = minimax(board, False, computer_marker, player_marker)
                board[i] = " "
                best = max(best, score)
        return best
    else:
        best = 100
        for i in range(9):
            if board[i] == " ":
                board[i] = player_marker
                score = minimax(board, True, computer_marker, player_marker)
                board[i] = " "
                best = min(best, score)
        return best


def computer_move(board, computer_marker, player_marker):
    best_score = -100
    move = None
    
    for i in range(9):
        if board[i] == " ":
            board[i] = computer_marker
            score = minimax(board, False, computer_marker, player_marker)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    
    if move is not None:
        board[move] = computer_marker


def main():
    board = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
    
    print("XO Game Setup")
    
    # 1. Choose Marker
    while True:
        player_marker = input("Choose your marker (X or O): ").strip().upper()
        if player_marker in ["X", "O"]:
            break
        print("Invalid choice. Please choose X or O.")
    
    computer_marker = "O" if player_marker == "X" else "X"
    
    # 2. Choose Turn Order
    while True:
        first = input("Do you want to play first? (y/n): ").strip().lower()
        if first in ["y", "n"]:
            break
        print("Invalid choice. Please choose y or n.")
    
    current_turn = "Player" if first == "y" else "Computer"
    
    print(f"\nYou are {player_marker}. Computer is {computer_marker}.")
    print(f"{current_turn} goes first.\n")

    while True:
        print_board(board)
        
        result = check_winner(board)
        if result:
            break
            
        if current_turn == "Player":
            try:
                user_input = input("Choose position (1-9): ").strip()
                if not user_input.isdigit():
                     print("Please enter a number.")
                     continue
                pos = int(user_input) - 1
                if pos < 0 or pos > 8:
                    print("Invalid position. Choose 1-9.")
                    continue
            except ValueError:
                print("Invalid input.")
                continue

            if board[pos] != " ":
                print("Place is not empty")
                continue

            board[pos] = player_marker
            print(f"You placed {player_marker}")
            current_turn = "Computer"
        else:
            print(f"Computer ({computer_marker}) is thinking...")
            computer_move(board, computer_marker, player_marker)
            current_turn = "Player"

    if result == player_marker:
        print(f"You ({player_marker}) won the game!")
    elif result == computer_marker:
        print(f"Computer ({computer_marker}) won the game, You Lost!")
    else:
        print("Game ended in a draw.")

if __name__ == "__main__":
    main()