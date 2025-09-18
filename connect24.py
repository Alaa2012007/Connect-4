import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import copy
p1 = 1
p2 = 2
board = [[0 for _ in range(7)] for _ in range(6)]
count = [0 for _ in range(7)]
s = board
c = count

# ==== YOUR LOGIC FUNCTIONS (unchanged) ====
def Actions(s, c):
    return [i for i in range(7) if c[i] < 6]

def Result(s, a, player, c):
    new_s = copy.deepcopy(s)
    new_c = c.copy()
    i = 5
    while i >= 0:
        if new_s[i][a] == 0:
            new_s[i][a] = player
            new_c[a] += 1
            break
        i -= 1
    return new_s, new_c, i

def Terminal(s, c, row, col):
    if not Actions(s, c) or wins(s,row, col, 1) == 4 or wins(s,row, col, 2) == 4:
        return True
    return False

def Utility(s, c, row, col):
    if not Actions(s, c):
        return 0
    if wins(s,row, col, 2) == 4:
        return 100
    if wins(s,row, col, 1) == 4:
        return -1000
    return 0
def window (row,col):
    pass
def EvaluateFun(s, row, col):
    x = 0
    player_1 = wins(s, row, col, 1)
    player_2 = wins(s, row, col, 2)
    if player_1 == 3:
        x += -5
    if player_2 == 3:
        x += 7
    if player_1 == 2:
        x += -2
    if player_2 == 2:
        x += 4
    if col == 4:
        x += 3
    return x

def Max_value(s, c, row, col, depth, alpha, Beta):
    if Terminal(s, c, row, col):
        return Utility(s, c, row, col)
    if depth == 0:
        return EvaluateFun(s, row, col)
    for action in Actions(s, c):
        new_s, new_c, new_row = Result(s, action, 2, c)
        alpha = max(alpha, Min_value(new_s, new_c, new_row, action, depth-1, alpha, Beta))
        if alpha > Beta:
            break
    return alpha

def Min_value(s, c, row, col, depth, alpha, Beta):
    if Terminal(s, c, row, col):
        return Utility(s, c, row, col)
    if depth == 0:
        return EvaluateFun(s, row, col)
    for action in Actions(s, c):
        new_s, new_c, new_row = Result(s, action, 1, c)
        Beta = min(Beta, Max_value(new_s, new_c, new_row, action, depth-1, alpha, Beta))
        if alpha > Beta:
            break
    return Beta

def count_in_direction(s, r, c, dr, dc, player):
    if not (0 <= r < 6 and 0 <= c < 7):
        return 0
    if s[r][c] != player:
        return 0
    return 1 + count_in_direction(s, r + dr, c + dc, dr, dc, player)

def wins(s, i, x, p):
    total1 = count_in_direction(s, i, x, 0, 1, p) + count_in_direction(s, i, x, 0, -1, p) - 1
    total2 = count_in_direction(s, i, x, 1, 0, p) + count_in_direction(s, i, x, -1, 0, p) - 1
    total3 = count_in_direction(s, i, x, -1, -1, p) + count_in_direction(s, i, x, 1, 1, p) - 1
    total4 = count_in_direction(s, i, x, -1, 1, p) + count_in_direction(s, i, x, 1, -1, p) - 1
    return max(total4, total3, total2, total1)

def insert(x, p):
    i = 5
    while i >= 0:
        if board[i][x] == 0:
            board[i][x] = p
            count[x] += 1
            break
        i -= 1
    update_gui()
    www=wins(board, i, x, p)
    if www >= 4:
        if p == 1:
            show_winner("You win!")
        elif p == 2:
            show_winner("Computer wins!")
    return www
def restart_game():
    global board, count, current_player
    board = [[0 for _ in range(7)] for _ in range(6)]
    count = [0 for _ in range(7)]
    current_player[0] = 1
    update_gui()

def show_winner(message):
    answer = messagebox.askquestion("Game Over", f"{message}\nDo you want to restart the game?")
    if answer == 'yes':
        restart_game()
    else:
        root.quit()        

# ==== GUI PART ====
root = tk.Tk()
root.title("Connect 4 - By Loulou ❤️")

# Create a frame for tabs and game board


# Add a Notebook (tab control) for difficulty levels

canvas = tk.Canvas(root, width=560, height=480, bg="blue")
canvas.pack()
circles = [[canvas.create_oval(j*80+5, i*80+5, j*80+75, i*80+75, fill="white") for j in range(7)] for i in range(6)]
# Display Current Player

# Difficulty Options


current_player = [1]  # to make it mutable in nested functions

def update_gui():
    for i in range(6):
        for j in range(7):
            color = "white"
            if board[i][j] == 1:
                color = "red"
            elif board[i][j] == 2:
                color = "yellow"
            canvas.itemconfig(circles[i][j], fill=color)

def ai_move():
    best_score = -1000000000
    best_action = None
    available = [i for i in range(7) if count[i] < 6]
    if not available:
         show_winner("No One,s win")
    for action in available:
        temp_board, temp_count, temp_row = Result(board, action, 2, count)
        score = Min_value(temp_board, temp_count, temp_row, action, 4, -10000000000, 10000000000)
        if score > best_score:
            best_score = score
            best_action = action
    if insert(best_action, 2) >= 4:
        print("Computer wins!")
        root.quit()

    else:
        current_player[0] = 1

def click(event):
    if current_player[0] != 1:
        return
    available = [i for i in range(7) if count[i] < 6]
    if not available:
         show_winner("No One,s win")
    col = event.x // 80
    if col < 0 or col >= 7 or count[col] >= 6:
        return
    if insert(col, 1) >= 4:
        print("You win!")
        root.quit()

    else:
        current_player[0] = 2
        root.after(5, ai_move)

canvas.bind("<Button-1>", click)
update_gui()
root.mainloop()
print("GG")