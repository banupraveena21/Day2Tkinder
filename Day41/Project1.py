# USER LOGIN FORM

import tkinter as tk

# Dummy credentials (for validation simulation)
VALID_USERNAME = "admin"
VALID_PASSWORD = "password123"

def validate_login():
    username = username_entry.get()
    password = password_entry.get()
    
    if not username or not password:
        message_label.config(text="Please enter both username and password.", fg="red")
    elif username == VALID_USERNAME and password == VALID_PASSWORD:
        message_label.config(text="Login Successful!", fg="green")
    else:
        message_label.config(text="Invalid Credentials", fg="red")

def clear_fields():
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)
    message_label.config(text="")

# Set up the main window
root = tk.Tk()
root.title("Login Form")
root.geometry("300x250")

# Instruction label
instruction_label = tk.Label(root, text="Please login to continue", font=("Arial", 12))
instruction_label.pack(pady=10)

# Username label and entry
tk.Label(root, text="Username:").pack()
username_entry = tk.Entry(root)
username_entry.pack()

# Password label and entry
tk.Label(root, text="Password:").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()

# Message label (for error/success messages)
message_label = tk.Label(root, text="", font=("Arial", 10))
message_label.pack(pady=10)

# Login button
login_button = tk.Button(root, text="Login", command=validate_login)
login_button.pack(pady=5)

# Clear button
clear_button = tk.Button(root, text="Clear", command=clear_fields)
clear_button.pack()

# Run the GUI loop
root.mainloop()
