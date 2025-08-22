# INTERACTIVE DRAWING PAD

import tkinter as tk
from tkinter import ttk

# Initialize main window
root = tk.Tk()
root.title("Interactive Drawing Pad")
root.geometry("600x500")

# ---- Top Controls Frame ----
control_frame = tk.Frame(root)
control_frame.pack(pady=10)

# Shape Selector
tk.Label(control_frame, text="Shape:").grid(row=0, column=0, padx=5)
shape_var = tk.StringVar(value="Rectangle")
shape_selector = ttk.Combobox(control_frame, textvariable=shape_var, values=["Rectangle", "Oval", "Line"], state="readonly", width=10)
shape_selector.grid(row=0, column=1, padx=5)

# Size Selector
tk.Label(control_frame, text="Size:").grid(row=0, column=2, padx=5)
size_var = tk.StringVar(value="50")
size_spinbox = tk.Spinbox(control_frame, from_=10, to=200, textvariable=size_var, width=5)
size_spinbox.grid(row=0, column=3, padx=5)

# ---- Canvas for Drawing ----
canvas = tk.Canvas(root, bg="white", width=400, height=300)
canvas.pack(pady=10)

# ---- Listbox + Scrollbar ----
list_frame = tk.Frame(root)
list_frame.pack()

shape_listbox = tk.Listbox(list_frame, width=40, height=8)
shape_listbox.pack(side=tk.LEFT, padx=(10, 0))

scrollbar = tk.Scrollbar(list_frame, command=shape_listbox.yview)
scrollbar.pack(side=tk.LEFT, fill=tk.Y)

shape_listbox.config(yscrollcommand=scrollbar.set)

# ---- Drawing Logic ----
shape_count = 0

def draw_shape(event):
    global shape_count
    shape = shape_var.get()
    size = int(size_var.get())

    x, y = event.x, event.y

    # Animation parameters
    steps = 10
    delay = 20  # ms
    increment = size / steps
    current_step = 1

    def animate():
        nonlocal current_step
        if current_step > steps:
            return

        s = int(increment * current_step)
        if shape == "Rectangle":
            item = canvas.create_rectangle(x - s//2, y - s//2, x + s//2, y + s//2, fill="skyblue", outline="black")
        elif shape == "Oval":
            item = canvas.create_oval(x - s//2, y - s//2, x + s//2, y + s//2, fill="lightgreen", outline="black")
        elif shape == "Line":
            item = canvas.create_line(x - s//2, y - s//2, x + s//2, y + s//2, fill="black", width=2)

        canvas.after(delay, lambda: (canvas.delete(item), animate()) if current_step < steps else None)
        current_step += 1

    # Final draw (after animation completes)
    def final_draw():
        global shape_count

        if shape == "Rectangle":
            canvas.create_rectangle(x - size//2, y - size//2, x + size//2, y + size//2, fill="skyblue", outline="black")
        elif shape == "Oval":
            canvas.create_oval(x - size//2, y - size//2, x + size//2, y + size//2, fill="lightgreen", outline="black")
        elif shape == "Line":
            canvas.create_line(x - size//2, y - size//2, x + size//2, y + size//2, fill="black", width=2)

        shape_count += 1
        shape_listbox.insert(tk.END, f"{shape_count}. {shape} at ({x}, {y}) Size: {size}")

    animate()
    canvas.after(steps * delay, final_draw)

# Bind canvas click
canvas.bind("<Button-1>", draw_shape)

# Run the app
root.mainloop()
