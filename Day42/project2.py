# SIMPLE CAR ANIMATION

import tkinter as tk
from tkinter import ttk
import random

# Global state
race_running = False
paused = False
winner_count = 0

def start_race():
    global race_running, paused
    if race_running:
        return  # Race already in progress
    race_running = True
    paused = False

    # Reset positions
    canvas.coords(car1, 10, 50, 60, 80)
    canvas.coords(car2, 10, 120, 60, 150)

    run_race()

def run_race():
    global race_running, paused, winner_count

    if paused or not race_running:
        return

    mode = race_mode_var.get()
    interval = int(speed_spinbox.get())

    # Get current positions
    x1_1, _, x2_1, _ = canvas.coords(car1)
    x1_2, _, x2_2, _ = canvas.coords(car2)

    # Determine movement
    if mode == "Slow":
        dx1 = dx2 = 5
    elif mode == "Fast":
        dx1 = dx2 = 15
    elif mode == "Random":
        dx1 = random.randint(5, 15)
        dx2 = random.randint(5, 15)
    else:
        dx1 = dx2 = 10

    # Move cars
    canvas.move(car1, dx1, 0)
    canvas.move(car2, dx2, 0)

    # Check for winner
    if x2_1 >= canvas.winfo_width():
        winner_count += 1
        listbox.insert(tk.END, f"{winner_count}. Car 1 Wins!")
        race_running = False
        return
    elif x2_2 >= canvas.winfo_width():
        winner_count += 1
        listbox.insert(tk.END, f"{winner_count}. Car 2 Wins!")
        race_running = False
        return

    canvas.after(interval, run_race)

def toggle_pause(event):
    global paused
    if race_running:
        paused = not paused

# --- Main Window ---
root = tk.Tk()
root.title("Simple Race Car Animation")
root.geometry("700x500")

# --- Controls Frame ---
controls_frame = tk.Frame(root)
controls_frame.pack(pady=10)

# Race Mode
tk.Label(controls_frame, text="Mode:").grid(row=0, column=0, padx=5)
race_mode_var = tk.StringVar(value="Slow")
mode_combo = ttk.Combobox(controls_frame, textvariable=race_mode_var, values=["Slow", "Fast", "Random"], state="readonly", width=10)
mode_combo.grid(row=0, column=1, padx=5)

# Speed Spinbox
tk.Label(controls_frame, text="Interval (ms):").grid(row=0, column=2, padx=5)
speed_spinbox = tk.Spinbox(controls_frame, from_=10, to=200, width=5)
speed_spinbox.grid(row=0, column=3, padx=5)
speed_spinbox.delete(0, tk.END)
speed_spinbox.insert(0, "50")

# Start Button
start_button = tk.Button(controls_frame, text="Start Race", command=start_race)
start_button.grid(row=0, column=4, padx=10)

# --- Canvas (Race Track) ---
canvas = tk.Canvas(root, width=650, height=200, bg="gray")
canvas.pack(pady=10)

# Draw road lines
canvas.create_line(0, 100, 650, 100, fill="white", dash=(5, 2))
canvas.create_rectangle(0, 0, 650, 200, outline="black")  # Track border

# Cars (Rectangles)
car1 = canvas.create_rectangle(10, 50, 60, 80, fill="red")
car2 = canvas.create_rectangle(10, 120, 60, 150, fill="blue")

# Click on canvas to pause/resume
canvas.bind("<Button-1>", toggle_pause)

# --- Race History (Listbox + Scrollbar) ---
history_frame = tk.Frame(root)
history_frame.pack(pady=10)

tk.Label(history_frame, text="Race History:").pack(anchor="w")

scrollbar = tk.Scrollbar(history_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

listbox = tk.Listbox(history_frame, height=8, width=40, yscrollcommand=scrollbar.set)
listbox.pack(side=tk.LEFT)

scrollbar.config(command=listbox.yview)

# --- Run the App ---
root.mainloop()
