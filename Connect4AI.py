import tkinter as tk
from tkinter import messagebox
import copy
p1 = 1
p2 = 2
board = [[0 for _ in range(7)] for _ in range(6)]
count = [0 for _ in range(7)]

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
    
    if not Actions(s, c) or wins(s,row, col, 1) >= 4 or wins(s,row, col, 2) >= 4:
        return True
    return False


def Utility(s, c, row, col):
    if not Actions(s, c):
        return 0
    if wins(s,row, col, 2) >= 4:  # AI wins
        return 1000
    if wins(s,row, col, 1) >= 4:  # Player wins
        return -1000
    return 0

def is_threat(board, player):
    for col in range(7):
        if count[col] < 6:
            temp_board, temp_count, temp_row = Result(board, col, player, count)
            if wins(temp_board, temp_row, col, player) >= 4:
                return True
    return False

def EvaluateFun(s, row, col):
    score = 0
    player_1 = wins(s, row, col, p1)
    player_2 = wins(s, row, col, p2)
    if player_1 >= 3 and is_threat(s, p1):
        score -= 100  
    if player_2 >= 3 and is_threat(s, p2):
        score += 50 
    if player_1 >= 3:
        score -= 20
    if player_2 >= 3:
        score += 20
    if player_1 >= 2:
        score -= 5
    if player_2 >= 2:
        score += 5
    # إعطاء قيمة إضافية للعمود الأوسط والمجاورين له
    if col == 3:
        score += 3  # أفضل عمود (المركز)
    elif col in [2, 4]:
        score += 2  # أعمدة جنب المركز
    elif col in [1, 5]:
        score += 0.5  # مفيدة برضو بس أقل
    # التهديدات
    return score

def Max_value(s, c, row, col, depth, alpha, Beta):
    if Terminal(s, c, row, col):
        return Utility(s, c, row, col)
    if depth == 0:
        return EvaluateFun(s, row, col)
    for action in Actions(s, c):
        new_s, new_c, new_row = Result(s, action, 2, c)
        alpha = max(alpha, Min_value(new_s, new_c, new_row, action, depth-1, alpha, Beta))
        if alpha >= Beta:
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
        if alpha >= Beta:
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
    if wins(board, i, x, p) >= 4:
        show_winner("You win!" if p == p1 else "Computer wins!")
    elif all(c == 6 for c in count):
                show_winner("Draw!")

    return 

def show_winner(message):
    flash_bg("#20de50")  # وميض أخضر عند الفوز
    # Create a pop-up message box for the winner
    messagebox.showinfo("Game Over", message)
    root.quit()  # End the game

# ==== GUI PART ====
import itertools
root = tk.Tk()
root.title("Connect 4 - By the greatest upcoming programmers❤")
root.geometry("580x500")  #حجم اللعبة
root.resizable(True, True) #بيمنع التكبير او التصغير

# الالوان المتحركة
#كذا لون بيتغيروا ف سايكل معينه يخواتي
bg_colors = itertools.cycle([ "#000000"])
#بتخلي البرنامج ياخد اول لون وبعدها ال بعده ويقعد يكرر السيكل دى
current_bg = next(bg_colors)
#كانفاس دة كأنه السبورة البيضا ال برسم عليها اللعبة
canvas = tk.Canvas(root, width=560, height=480, highlightthickness=0)
#padding دة ال هو المسافة بين الايطار والبونتس ال عند الحواف
canvas.pack(padx=8 , pady=8)



#الدواير
circles = [[canvas.create_oval(
    j*80+5, i*80+5, j*80+75, i*80+75, fill="#23232e", outline="#ffffff", width=2 #الدايرة بتبقي رمادى لما تبقي فاضية
) for j in range(7)] for i in range(6)] #بيعمل مصفوفة 6*7 كل عنصر فيها بيمثل دايرة


current_player = [1]  # to make it mutable in nested functions

def update_gui():
    # خلفية حسب الدور
    # if current_player[0] == 1:
    #     root.configure(bg="#1E1E2F")
    #     canvas.configure(bg="#1E1E2F")
    # else:
    #     root.configure(bg="#111118")
    #     canvas.configure(bg="#111118")

    for i in range(6):
        for j in range(7):
            color = "#000000"
            if board[i][j] == 1:
                color = "#f79090"  # turquoise
            elif board[i][j] == 2:
                color = "#e0aaff"  # orange
            canvas.itemconfig(circles[i][j], fill=color)
#دى ال بتخلي الخلفية تتحرك
def animate_bg():
    global current_bg
    current_bg = next(bg_colors)
    root.configure(bg=current_bg)
    #canvas.configure(bg=current_bg)
    root.after(1000, animate_bg)

def flash_bg(color, times=4): # بتعمل وميض 
    def toggle(i):
        if i % 2 == 0:
            root.configure(bg=color)
            canvas.configure(bg=color)
        else:
            update_gui()
        if i < times * 2:
            root.after(100, lambda: toggle(i+1))
    toggle(0)

# def show_winner(message):
#     root.after(400, lambda: messagebox.showinfo("Game Over", message)) #بعد 0.4 ثانيه من الفوز هتظهر الرساله دى
#     root.after(1500, root.destroy) #اللعبه هتعيد نفسها بعد 0.6 ثانيه 

def ai_move():
    best_score = float('-inf')
    best_action = None
    available = [i for i in range(7) if count[i] < 6]
    for action in available:
        temp_board, temp_count, temp_row = Result(board, action, p2, count)
        score = Min_value(temp_board, temp_count, temp_row, action, 4, float('-inf'), float('inf'))
        if score > best_score:
            best_score = score
            best_action = action
    insert(best_action, p2) 
    current_player[0] = p1

def click(event):
    if current_player[0] != p1:
        return
    col = event.x // 80
    if col < 0 or col >= 7 or count[col] >= 6:
        return
    insert(col, p1)     
    current_player[0] = p2
    root.after(5, ai_move)
canvas.bind("<Button-1>", click) #عشان ينادى علي blind لما ادوس ع الكانفاس
update_gui()
animate_bg()  # يشغل الخلفيه المتدرجة
root.mainloop() #عشان يتفاعل مع المستخدم