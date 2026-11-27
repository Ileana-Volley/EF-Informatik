board = [
    [2, 4, 1, 8, 8],
    [4, 2, 8, 2, 1],
    [4, 4, 8, 4, 2],
    [2, 8, 1, 4, 1],
    [2, 4, 4, 4, 4]
]

def board_anzeigen:
    for zeile in board:
        for zelle in zeile:
            print(' -', end='')
        print(' ')
        for zelle in zeile:
            print(f'|{zelle}', end='')
        print('|')

    for zelle in board[0]:
        print(' -', end='')
    print(' ')

x_achse=int(input('Gib die x-Koordinate ein (1-5):'))
y_achse=int(input('Gib die y-Koordinate ein (1-5):'))


board[x_achse-1][y_achse-1] = ' '

for zeile in board:
    for zelle in zeile:
        print(' -', end='')
    print(' ')
    for zelle in zeile:
        print(f'|{zelle}', end='')
    print('|')

for zelle in board[0]:
    print(' -', end='')
print(' ')