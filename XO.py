import random
import os

if not os.path.exists("game_stats"):
    os.makedirs("game_stats")

game_count = 0
x_wins = 0
o_wins = 0
draws = 0

print("=== Tic-Tac-Toe ===")

while True:
    while True:
        try:
            mode = int(input("1 - Player vs Player\n2 - Player vs Bot\nSelect game mode: "))
            if mode == 1 or mode == 2:
                break
            else:
                print("Error! Please enter 1 or 2")
        except:
            print("Error! Please enter 1 or 2")

    while True:
        try:
            size = int(input("Enter the size of the board (3-9): "))
            if size >= 3 and size <= 9:
                break
            else:
                print("Invalid size, please enter again.")
        except:
            print("Invalid size, please enter again.")

    board = []
    for i in range(size):
        row = []
        for j in range(size):
            row.append('.')
        board.append(row)

    current_player = random.choice(['X', 'O'])
    game_over = False

    while not game_over:
        print("\n   ", end="")
        for i in range(size):
            print(i + 1, end=" ")
        print()
        
        for i in range(size):
            print(i + 1, end=" ")
            for j in range(size):
                print(board[i][j], end=" ")
            print()

        if mode == 1 or current_player == 'X':
            while True:
                try:
                    move = input(f"{current_player}'s turn. Enter row and column (e.g. 1 2): ")
                    parts = move.split()
                    if len(parts) != 2:
                        print("Invalid input, please enter two numbers separated by space.")
                        continue
                        
                    row = int(parts[0]) - 1
                    col = int(parts[1]) - 1
                    
                    if row >= 0 and row < size and col >= 0 and col < size:
                        if board[row][col] == '.':
                            board[row][col] = current_player
                            break
                        else:
                            print("This cell is already occupied!")
                    else:
                        print(f"Invalid coordinates! Please enter numbers between 1 and {size}")
                except:
                    print("Please enter only numbers!")
        else:
            empty_cells = []
            for i in range(size):
                for j in range(size):
                    if board[i][j] == '.':
                        empty_cells.append((i, j))
            row, col = random.choice(empty_cells)
            board[row][col] = current_player

        win = False

        for i in range(size):
            row_win = True
            for j in range(size):
                if board[i][j] != current_player:
                    row_win = False
                    break
            if row_win:
                win = True
                break

        if not win:
            for i in range(size):
                col_win = True
                for j in range(size):
                    if board[j][i] != current_player:
                        col_win = False
                        break
                if col_win:
                    win = True
                    break

        if not win:
            diag1_win = True
            for i in range(size):
                if board[i][i] != current_player:
                    diag1_win = False
                    break
            if diag1_win:
                win = True
        
        if not win:
            diag2_win = True
            for i in range(size):
                if board[i][size-1-i] != current_player:
                    diag2_win = False
                    break
            if diag2_win:
                win = True

        draw = True
        for i in range(size):
            for j in range(size):
                if board[i][j] == '.':
                    draw = False
                    break
            if not draw:
                break


        if win:
            print("\n   ", end="")
            for i in range(size):
                print(i + 1, end=" ")
            print()
            
            for i in range(size):
                print(i + 1, end=" ")
                for j in range(size):
                    print(board[i][j], end=" ")
                print()

            if mode == 2 and current_player == 'O':
                print(f"\nBot wins!")
                winner = "Bot"
            else:
                print(f"\nPlayer {current_player} wins!")
                winner = current_player
            
            game_count += 1
            if winner == "X":
                x_wins += 1
            elif winner == "O":
                o_wins += 1

            with open("game_stats/stats.txt", "w") as f:
                f.write(f"Total games: {game_count}\n")
                f.write(f"X wins: {x_wins}\n")
                f.write(f"O wins: {o_wins}\n")
                f.write(f"Draws: {draws}\n")

            game_over = True
            
        elif draw:
            print("\n   ", end="")
            for i in range(size):
                print(i + 1, end=" ")
            print()
            
            for i in range(size):
                print(i + 1, end=" ")
                for j in range(size):
                    print(board[i][j], end=" ")
                print()
                
            print("\nDraw!")
            game_count += 1
            draws += 1

            with open("game_stats/stats.txt", "w") as f:
                f.write(f"Total games: {game_count}\n")
                f.write(f"X wins: {x_wins}\n")
                f.write(f"O wins: {o_wins}\n")
                f.write(f"Draws: {draws}\n")

            game_over = True
        else:
            current_player = 'O' if current_player == 'X' else 'X'

    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again == 'no':
        print("Thanks for playing!")
        break