# -*- coding: utf-8 -*-
"""
Created on Fri Apr 24 01:45:49 2026

@author: charvi
"""

import tkinter as tk
from tkinter import messagebox

# ---------------- MAIN SETUP ---------------- #
root = tk.Tk()
root.title("Tic Tac Toe - AI Mode")
root.geometry("300x350")

board = [""] * 9
buttons = []

human = "X"
ai = "O"

win_conditions = [
    [0,1,2], [3,4,5], [6,7,8],
    [0,3,6], [1,4,7], [2,5,8],
    [0,4,8], [2,4,6]
]

# ---------------- CHECK FUNCTIONS ---------------- #
def check_winner(b, player):
    for c in win_conditions:
        if b[c[0]] == b[c[1]] == b[c[2]] == player:
            return True
    return False

def check_draw(b):
    return "" not in b

# ---------------- MINIMAX AI ---------------- #
def minimax(b, is_maximizing):
    if check_winner(b, ai):
        return 1
    if check_winner(b, human):
        return -1
    if check_draw(b):
        return 0

    if is_maximizing:
        best_score = -999
        for i in range(9):
            if b[i] == "":
                b[i] = ai
                score = minimax(b, False)
                b[i] = ""
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = 999
        for i in range(9):
            if b[i] == "":
                b[i] = human
                score = minimax(b, True)
                b[i] = ""
                best_score = min(score, best_score)
        return best_score

# ---------------- AI MOVE ---------------- #
def ai_move():
    best_score = -999
    move = -1

    for i in range(9):
        if board[i] == "":
            board[i] = ai
            score = minimax(board, False)
            board[i] = ""

            if score > best_score:
                best_score = score
                move = i

    if move != -1:
        board[move] = ai
        buttons[move].config(text=ai)

# ---------------- GAME LOGIC ---------------- #
def button_click(index):
    if board[index] == "":
        board[index] = human
        buttons[index].config(text=human)

        if check_winner(board, human):
            messagebox.showinfo("Game Over", "You Win!")
            reset_game()
            return

        if check_draw(board):
            messagebox.showinfo("Game Over", "Draw!")
            reset_game()
            return

        # AI turn
        ai_move()

        if check_winner(board, ai):
            messagebox.showinfo("Game Over", "AI Wins!")
            reset_game()
            return

        if check_draw(board):
            messagebox.showinfo("Game Over", "Draw!")
            reset_game()
            return

# ---------------- RESET ---------------- #
def reset_game():
    global board
    board = [""] * 9
    for b in buttons:
        b.config(text="")

# ---------------- UI BUTTONS ---------------- #
for i in range(9):
    btn = tk.Button(root, text="", font=("Arial", 20),
                    width=5, height=2,
                    command=lambda i=i: button_click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

reset_btn = tk.Button(root, text="Reset", command=reset_game)
reset_btn.grid(row=3, column=0, columnspan=3)

root.mainloop()