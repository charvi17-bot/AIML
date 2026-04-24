# -*- coding: utf-8 -*-
"""
Created on Fri Apr 24 01:45:59 2026

@author: charvi
"""

import tkinter as tk
from tkinter import messagebox

# Room Data
rooms = {
    "Standard Room": {"price": 2000, "capacity": 2, "comfort": 1},
    "Deluxe Room": {"price": 3500, "capacity": 3, "comfort": 2},
    "Suite": {"price": 5000, "capacity": 5, "comfort": 3}
}

# Create window
root = tk.Tk()
root.title("AI Hotel Recommendation System")
root.geometry("450x500")

tk.Label(root, text="AI Hotel Recommendation System", 
         font=("Arial", 16, "bold")).pack(pady=10)

# User Inputs
tk.Label(root, text="Customer Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Budget per Day (₹)").pack()
budget_entry = tk.Entry(root)
budget_entry.pack()

tk.Label(root, text="Number of Guests").pack()
guests_entry = tk.Entry(root)
guests_entry.pack()

tk.Label(root, text="Comfort Level (1-Low, 2-Medium, 3-High)").pack()
comfort_entry = tk.Entry(root)
comfort_entry.pack()

tk.Label(root, text="Number of Days").pack()
days_entry = tk.Entry(root)
days_entry.pack()

result_text = tk.Text(root, height=10, width=50)
result_text.pack(pady=10)

# AI Recommendation Logic
def recommend_room():
    try:
        name = name_entry.get()
        budget = int(budget_entry.get())
        guests = int(guests_entry.get())
        comfort = int(comfort_entry.get())
        days = int(days_entry.get())
    except:
        messagebox.showerror("Error", "Please enter valid inputs")
        return

    best_room = None

    for room, details in rooms.items():
        if (details["price"] <= budget and
            details["capacity"] >= guests and
            details["comfort"] >= comfort):
            best_room = room

    if best_room is None:
        messagebox.showinfo("Result", "No suitable room found")
        return

    price = rooms[best_room]["price"]
    total = price * days

    result_text.delete("1.0", tk.END)
    result_text.insert(tk.END, "----- RECOMMENDED ROOM -----\n")
    result_text.insert(tk.END, f"Customer: {name}\n")
    result_text.insert(tk.END, f"Recommended Room: {best_room}\n")
    result_text.insert(tk.END, f"Price per Day: ₹{price}\n")
    result_text.insert(tk.END, f"Days: {days}\n")
    result_text.insert(tk.END, f"\nTotal Bill: ₹{total}\n")

tk.Button(root, text="Get AI Recommendation", 
          command=recommend_room).pack(pady=5)

tk.Button(root, text="Exit", command=root.quit).pack()

root.mainloop()