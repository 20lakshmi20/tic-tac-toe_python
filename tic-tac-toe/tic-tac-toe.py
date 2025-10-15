import tkinter as tk
import random

root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("300x350")
root.resizable(False, False)

buttons = []
player = "X"
computer = "O"

label = tk.Label(root, text="Your turn: X", font=("Comic Sans MS", 16))
label.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

def show_custom_message(msg):
    popup = tk.Toplevel()
    popup.title("Game Over")
    popup.geometry("250x100")
    popup.resizable(False, False)
    popup.config(bg="#f0f0f0")
    
    lbl = tk.Label(popup, text=msg, font=("Comic Sans MS", 14), bg="#f0f0f0")
    lbl.pack(pady=15)
    
    btn = tk.Button(popup, text="OK", font=("Comic Sans MS", 12), command=popup.destroy)
    btn.pack()

def check_winner():
    for i in range(3):
        if buttons[i][0]["text"] == buttons[i][1]["text"] == buttons[i][2]["text"] != "":
            return True
        if buttons[0][i]["text"] == buttons[1][i]["text"] == buttons[2][i]["text"] != "":
            return True
    if buttons[0][0]["text"] == buttons[1][1]["text"] == buttons[2][2]["text"] != "":
        return True
    if buttons[0][2]["text"] == buttons[1][1]["text"] == buttons[2][0]["text"] != "":
        return True
    return False
def reset():
    for i in range(3):
        for j in range(3):
            buttons[i][j]["text"] = ""
    label.config(text="Your turn: X")

def computer_move():
    empty = [(i,j) for i in range(3) for j in range(3) if buttons[i][j]["text"] == ""]
    if empty:
        r, c = random.choice(empty)
        buttons[r][c]["text"] = computer
        if check_winner():
            show_custom_message("Computer wins!")
            reset()
        elif all(buttons[i][j]["text"] != "" for i in range(3) for j in range(3)):
            show_custom_message("It's a draw!")
            reset()
        else:
            label.config(text="Your turn: X")

def click(r, c):
    if buttons[r][c]["text"] == "":
        buttons[r][c]["text"] = player
        if check_winner():
            show_custom_message("You win!")
            reset()
        elif all(buttons[i][j]["text"] != "" for i in range(3) for j in range(3)):
            show_custom_message("It's a draw!")
            reset()
        else:
            label.config(text="Computer's turn")
            root.after(400, computer_move)

for i in range(3):
    row = []
    for j in range(3):
        b = tk.Button(frame, text="", font=("Comic Sans MS", 24),width=4, height=1, bg="#f0f0f0", fg="#333",activebackground="#ddd", command=lambda r=i, c=j: click(r, c))
        b.grid(row=i, column=j, padx=3, pady=3)
        row.append(b)
    buttons.append(row)

reset_btn = tk.Button(root, text="Reset Game", font=("Comic Sans MS", 14),
                      bg="#ffcccc", command=reset)
reset_btn.pack(pady=10)

root.mainloop()
