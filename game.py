# /// script
# name = "connect4"
# requires-python = ">=3.6"
# dependencies = []
# ///


def main() -> None:
    # Initialization and selecting of game mode (1 - pvc, 2 - cvp, 3 - pvp)
    connect_board = [
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
    ]
    from random import randint

    y = input(
        "Hi, welcome to connect 4.\nWho will start first?\n"
        "Enter 1 for computer to start or 2 for you to start \
        or 3 to play against another player!"
    )

    # Define function to take player 1's move
    def play_user():
        use = int(input("what row would you like to play your ball in? \
                        (Player 1's turn)"))
        for k in range(5, -1, -1):
            if connect_board[k][use - 1] == 0:
                connect_board[k][use - 1] = 1
                break
        else:
            print("illegal move, try again")
            play_user()

    # Define function to make computer's move
    def play_comp():
        usec = randint(0, 6)
        for k in range(5, -1, -1):
            if connect_board[k][usec - 1] == 0:
                connect_board[k][usec - 1] = 2
                break
        else:
            play_comp()

    # Define function to take player 2's move
    def play_user2():
        use = int(input("what row would you like to play your ball in? \
                        (Player 2's turn)"))
        for k in range(5, -1, -1):
            if connect_board[k][use - 1] == 0:
                connect_board[k][use - 1] = 3
                break
        else:
            print("illegal move, please try again")
            play_user()

    # Define function to check vertical win condition for player 1
    def win_condition_p1h():
        for i in range(0, 6):
            for j in range(4):
                if (
                    connect_board[i][j] == 1
                    and connect_board[i][j + 1] == 1
                    and connect_board[i][j + 2] == 1
                    and connect_board[i][j + 3] == 1
                ):
                    for row in connect_board:
                        print(row)
                    print("player 1 has won")
                    quit()

    # Define function to check vertical win condition for player 2
    def win_condition_p2h():
        for i in range(0, 6):
            for j in range(4):
                if (
                    connect_board[i][j] == 3
                    and connect_board[i][j + 1] == 3
                    and connect_board[i][j + 2] == 3
                    and connect_board[i][j + 3] == 3
                ):
                    for row in connect_board:
                        print(row)
                    print("player 2 has won")
                    quit()

    # Define function to check vertical win condition for the computer
    def win_condition_csh():
        for i in range(0, 6):
            for j in range(4):
                if (
                    connect_board[i][j] == 2
                    and connect_board[i][j + 1] == 2
                    and connect_board[i][j + 2] == 2
                    and connect_board[i][j + 3] == 2
                ):
                    for row in connect_board:
                        print(row)
                    print("computer has won")
                    quit()

    # Define function to check horizontal win condition for player 1
    def win_condition_p1v():
        for i in range(3):
            for j in range(7):
                if (
                    connect_board[i][j] == 1
                    and connect_board[i + 1][j] == 1
                    and connect_board[i + 2][j] == 1
                    and connect_board[i + 3][j] == 1
                ):
                    for row in connect_board:
                        print(row)
                    print("player 1 has won")
                    quit()

    # Define function to check horizontal win condition for player 2
    def win_condition_p2v():
        for i in range(3):
            for j in range(7):
                if (
                    connect_board[i][j] == 3
                    and connect_board[i + 1][j] == 3
                    and connect_board[i + 2][j] == 3
                    and connect_board[i + 3][j] == 3
                ):
                    for row in connect_board:
                        print(row)
                    print("player 2 has won")
                    quit()

    # Define function to check horizontal win condition for the computer
    def win_condition_csv():
        for i in range(3):
            for j in range(7):
                if (
                    connect_board[i][j] == 2
                    and connect_board[i + 1][j] == 2
                    and connect_board[i + 2][j] == 2
                    and connect_board[i + 3][j] == 2
                ):
                    for row in connect_board:
                        print(row)
                    print("computer has won")
                    quit()

    # Define function to check forward diagonal win condition
    def win_condition_d1():
        for i in range(4):
            for j in range(3):
                if (
                    connect_board[j][i] == 1
                    and connect_board[j + 1][i + 1] == 1
                    and connect_board[j + 2][i + 2] == 1
                    and connect_board[j + 3][i + 3] == 1
                ):
                    for row in connect_board:
                        print(row)
                    print("player 1 has won")
                    quit()
                elif (
                    connect_board[j][i] == 2
                    and connect_board[j + 1][i + 1] == 2
                    and connect_board[j + 2][i + 2] == 2
                    and connect_board[j + 3][i + 3] == 2
                ):
                    for row in connect_board:
                        print(row)
                    print("computer has won")
                    quit()
                elif (
                    connect_board[j][i] == 3
                    and connect_board[j + 1][i + 1] == 3
                    and connect_board[j + 2][i + 2] == 3
                    and connect_board[j + 3][i + 3] == 3
                ):
                    for row in connect_board:
                        print(row)
                    print("player 2 has won")
                    quit()

    # Define function to check backwards diagonal win condition
    def win_condition_d2():
        for i in range(4):
            for j in range(3):
                if (
                    connect_board[j][i] == 1
                    and connect_board[j - 1][i + 1] == 1
                    and connect_board[j - 2][i + 2] == 1
                    and connect_board[j - 3][i + 3] == 1
                ):
                    for row in connect_board:
                        print(row)
                    print("player 1 has won")
                    quit()
                elif (
                    connect_board[j][i] == 2
                    and connect_board[j - 1][i + 1] == 2
                    and connect_board[j - 2][i + 2] == 2
                    and connect_board[j - 3][i + 3] == 2
                ):
                    for row in connect_board:
                        print(row)
                    print("computer has won")
                    quit()
                elif (
                    connect_board[j][i] == 3
                    and connect_board[j - 1][i + 1] == 3
                    and connect_board[j - 2][i + 2] == 3
                    and connect_board[j - 3][i + 3] == 3
                ):
                    for row in connect_board:
                        print(row)
                    print("player 2 has won")
                    quit()

    # While statement to implement previously defined functions
    while y == '1':
        play_comp()
        for row in connect_board:
            print(row)
        win_condition_p1h()
        win_condition_p1v()
        win_condition_csv()
        win_condition_csh()
        win_condition_d1()
        win_condition_d2()
        play_user()
        win_condition_p1h()
        win_condition_p1v()
        win_condition_csv()
        win_condition_csh()
        win_condition_d1()
        win_condition_d2()

    while y == '3':
        play_user()
        win_condition_p1h()
        win_condition_p1v()
        win_condition_csv()
        win_condition_csh()
        win_condition_d1()
        win_condition_d2()
        for row in connect_board:
            print(row)
        play_user2()
        win_condition_p1h()
        win_condition_p1v()
        win_condition_p2v()
        win_condition_p2h()
        win_condition_d1()
        win_condition_d2()
        for row in connect_board:
            print(row)

    while y == '2':
        play_user()
        win_condition_p1h()
        win_condition_p1v()
        win_condition_csv()
        win_condition_csh()
        win_condition_d1()
        win_condition_d2()
        play_comp()
        win_condition_p1h()
        win_condition_p1v()
        win_condition_csv()
        win_condition_csh()
        win_condition_d1()
        win_condition_d2()
        for row in connect_board:
            print(row)


if __name__ == "__main__":
    main()
