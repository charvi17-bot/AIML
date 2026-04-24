# -*- coding: utf-8 -*-
"""
Created on Fri Apr 24 10:07:06 2026

@author: charvi
"""

import tkinter as tk
from tkinter import messagebox

# ---------------- RECIPE DATABASE ---------------- #
recipes = {
    "pasta": {
        "ingredients": ["pasta", "tomato", "cheese", "salt"],
        "type": "veg"
    },
    "chicken curry": {
        "ingredients": ["chicken", "onion", "spices", "oil"],
        "type": "non-veg"
    },
    "sandwich": {
        "ingredients": ["bread", "cheese", "vegetables", "butter"],
        "type": "veg"
    },
    "omelette": {
        "ingredients": ["eggs", "salt", "oil", "onion"],
        "type": "non-veg"
    },
    "salad": {
        "ingredients": ["lettuce", "tomato", "cucumber", "salt"],
        "type": "veg"
    }
}

# ---------------- AI LOGIC ---------------- #
def recommend_recipe():
    user_ingredients = ingredient_entry.get().lower().split(",")
    preference = var.get()

    user_ingredients = [i.strip() for i in user_ingredients]

    best_recipe = None
    max_match = 0

    for recipe, data in recipes.items():
        if preference != "any" and data["type"] != preference:
            continue

        match_count = 0

        for item in data["ingredients"]:
            if item in user_ingredients:
                match_count += 1

        if match_count > max_match:
            max_match = match_count
            best_recipe = recipe

    result_box.delete("1.0", tk.END)

    if best_recipe:
        result_box.insert(tk.END, "🤖 AI Recommendation\n\n")
        result_box.insert(tk.END, f"Best Recipe: {best_recipe}\n")
        result_box.insert(tk.END, f"Match Score: {max_match}\n")
    else:
        messagebox.showinfo("Result", "No matching recipe found 😕")


# ---------------- GUI SETUP ---------------- #
root = tk.Tk()
root.title("AI Recipe Finder")
root.geometry("400x400")

tk.Label(root, text="🍲 AI Recipe Finder", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(root, text="Enter Ingredients (comma separated)").pack()
ingredient_entry = tk.Entry(root, width=40)
ingredient_entry.pack(pady=5)

tk.Label(root, text="Select Preference").pack()

var = tk.StringVar()
var.set("any")

tk.OptionMenu(root, var, "veg", "non-veg", "any").pack()

tk.Button(root, text="Find Recipe", command=recommend_recipe).pack(pady=10)

result_box = tk.Text(root, height=10, width=40)
result_box.pack(pady=10)

tk.Button(root, text="Exit", command=root.quit).pack()

root.mainloop()