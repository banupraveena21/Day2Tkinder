# CONTACT US FORM

import tkinter as tk

def submit_form():
    name = name_entry.get()
    email = email_entry.get()
    message = message_text.get("1.0", tk.END).strip()

    # Validation
    if not name or not email or not message:
        result_label.config(text="All fields are required.", fg="red")
    elif "@" not in email:
        result_label.config(text="Invalid email address.", fg="red")
    else:
        result = f"Name: {name}\nEmail: {email}\nMessage: {message}"
        result_label.config(text=result, fg="green")

def clear_form():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    message_text.delete("1.0", tk.END)
    result_label.config(text="")

# Main window setup
root = tk.Tk()
root.title("Contact Us Form")
root.geometry("400x400")

# Name
tk.Label(root, text="Name:").pack(anchor="w", padx=10, pady=(10, 0))
name_entry = tk.Entry(root, width=40)
name_entry.pack(padx=10)

# Email
tk.Label(root, text="Email:").pack(anchor="w", padx=10, pady=(10, 0))
email_entry = tk.Entry(root, width=40)
email_entry.pack(padx=10)

# Message
tk.Label(root, text="Message:").pack(anchor="w", padx=10, pady=(10, 0))
message_text = tk.Text(root, height=5, width=40)
message_text.pack(padx=10)

# Buttons
submit_button = tk.Button(root, text="Submit", command=submit_form)
submit_button.pack(pady=5)

clear_button = tk.Button(root, text="Clear", command=clear_form)
clear_button.pack()

# Result label
result_label = tk.Label(root, text="", wraplength=350, justify="left")
result_label.pack(pady=10)

# Run the application
root.mainloop()
