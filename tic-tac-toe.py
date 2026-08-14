def print_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def check_winner(board, player):
    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] == player and board[b] == player and board[c] == player:
            return True

    return False


def check_draw(board):
    return all(position in ["X", "O"] for position in board)


def play_game():
    board = ["1", "2", "3",
             "4", "5", "6",
             "7", "8", "9"]

    current_player = "X"

    while True:
        print_board(board)

        print(f"Player {current_player}'s turn")

        try:
            position = int(input("Choose a position (1-9): "))
        except ValueError:
            print("Please enter a number from 1 to 9.")
            continue

        if position < 1 or position > 9:
            print("Invalid position! Choose between 1 and 9.")
            continue

        index = position - 1

        if board[index] in ["X", "O"]:
            print("That position is already taken!")
            continue

        board[index] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print(f"🎉 Player {current_player} wins!")
            break

        if check_draw(board):
            print_board(board)
            print("🤝 It's a draw!")
            break

        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"


while True:
    play_game()

    again = input("\nDo you want to play again? (y/n): ").lower()

    if again != "y":
        print("Thanks for playing!")
        break