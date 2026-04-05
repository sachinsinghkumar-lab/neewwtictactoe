''' we will make the board using dictionary
in which keys will be location using
order of numpad. initially its values will
be empty and we type a number assigned to a
square and then a symbol is marked and printed
'''

theBoard = {'7': ' ' , '8': ' ' , '9': ' ',
            '4': ' ' , '5': ' ' , '6': ' ',
            '1': ' ' , '2': ' ' , '3': ' ', 
            }

board_keys = []
for key in theBoard:
    board_keys.append(key)

''' we wiull have to print the updated board after every move in
the game and we will make a function in which we will define the
print board function so that we can easily print the board everytime
by calling ts functon.'''

def printBoard(board):
    print(board['7'] +'|' + board['8'] + '|' + board['9'])
    print('-+-+-')
    print(board['4'] + '|' + board['5'] + '|' + board['6'])
    print('-+-+-')
    print(board['1'] + '|' + board['2'] + '|' + board['3'])

def game():
    turn = 'X'
    count = 0

    for i in range(10):
        printBoard(theBoard)
        print(f"its ur turn,{turn}.move to which place?")

        move = input()

        if theBoard[move] == ' ':
            theBoard[move] = turn
            count += 1
        else:
            print("that place is already filled.\n mve to which place?")
            continue

        if count >= 5:
            if theBoard['7'] == theBoard['8'] == theBoard['9'] != ' ':
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(f"****{turn}won. ****")
                break
            elif theBoard['4'] == theBoard['5'] == theBoard['6'] != ' ':
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(f"****{turn}won. ****")
                break
            elif theBoard['1'] == theBoard['2'] == theBoard['3'] != ' ':
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(f"****{turn}won. ****")
                break
            elif theBoard['1'] == theBoard['4'] == theBoard['7'] != ' ':
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(f"****{turn}won. ****")
                break
            elif theBoard['2'] == theBoard['5'] == theBoard['8'] != ' ':
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(f"****{turn}won. ****")
                break
            elif theBoard['3'] == theBoard['6'] == theBoard['9'] != ' ':
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(f"****{turn}won. ****")
                break
            elif theBoard['7'] == theBoard['5'] == theBoard['3'] != ' ':
                printBoard(theBoard)
                print("\nGAME OVER.\n")
                print(f"****{turn}won. ****")
                break
            elif theBoard['1'] == theBoard['5'] == theBoard['9'] != ' ':
                printBoard(theBoard)
                print("\nGAME OVER.\n")
                print(f"****{turn}won. ****")
                break

        #if its draw iffff its draw it is tieeeeee
        if count == 9:
            print("\ngame over.\n")
            print(f"U TIED*")

        #to changoing player after eveyr moving
        if turn == 'X':
            turn = '0'
        else:
            turn = 'X'

    #npw just askoing if game to be restareted or noo
    restart = input("Do you want to play again? (y/n)")
    if restart == "y" or restart == "Y":
        for key in board_keys:
            theBoard[key] = " "

        game()
    elif restart == "n" or restart == "N":
        print("ok bye")
    else:
        print("invalid procedure")


if __name__ == "__main__":
    game()

                
