# PERSONAL EXPENSE TRACKER

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
import csv
import datetime

class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Expense Tracker")
        self.transactions = []

        self.create_menu()
        self.create_toolbar()
        self.create_panedwindow()
        self.create_summary_frame()

    def create_menu(self):
        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=False)
        file_menu.add_command(label="Export...", command=self.export_transactions)
        menubar.add_cascade(label="File", menu=file_menu)

        edit_menu = tk.Menu(menubar, tearoff=False)
        edit_menu.add_command(label="Clear All", command=self.clear_all)
        menubar.add_cascade(label="Edit", menu=edit_menu)

        help_menu = tk.Menu(menubar, tearoff=False)
        help_menu.add_command(label="About", command=self.show_about)
        menubar.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menubar)

    def create_toolbar(self):
        toolbar = tk.Frame(self.root, bd=1, relief=tk.RAISED)
        add_btn = tk.Button(toolbar, text="Add", command=self.add_transaction)
        del_btn = tk.Button(toolbar, text="Delete", command=self.delete_transaction)
        add_btn.pack(side=tk.LEFT, padx=2, pady=2)
        del_btn.pack(side=tk.LEFT, padx=2, pady=2)
        toolbar.pack(side=tk.TOP, fill=tk.X)

    def create_panedwindow(self):
        pw = tk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        pw.pack(fill=tk.BOTH, expand=1)

        # Left panel: Categories
        self.category_frame = tk.Frame(pw)
        pw.add(self.category_frame, minsize=150)

        self.categories = ["Food", "Transport", "Bills"]
        self.cat_listbox = tk.Listbox(self.category_frame)
        self.cat_listbox.pack(fill=tk.BOTH, expand=1, side=tk.TOP)
        for cat in self.categories:
            self.cat_listbox.insert(tk.END, cat)
        tk.Button(self.category_frame, text="Add Category", command=self.add_category).pack(fill=tk.X)

        # Right panel: Transactions view
        self.trans_frame = tk.Frame(pw)
        pw.add(self.trans_frame, minsize=350)

        form = tk.Frame(self.trans_frame)
        form.pack(fill=tk.X, padx=5, pady=5)

        tk.Label(form, text="Date (YYYY-MM-DD):").grid(row=0, column=0, sticky=tk.E)
        tk.Label(form, text="Description:").grid(row=1, column=0, sticky=tk.E)
        tk.Label(form, text="Amount:").grid(row=2, column=0, sticky=tk.E)

        self.date_entry = tk.Entry(form)
        self.desc_entry = tk.Entry(form)
        self.amount_entry = tk.Entry(form)
        self.date_entry.grid(row=0, column=1, padx=5, pady=2)
        self.desc_entry.grid(row=1, column=1, padx=5, pady=2)
        self.amount_entry.grid(row=2, column=1, padx=5, pady=2)

        tk.Label(form, text="Category:").grid(row=3, column=0, sticky=tk.E)
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(form, textvariable=self.category_var, values=self.categories, state="readonly")
        self.category_combo.grid(row=3, column=1, padx=5, pady=2)

        self.tree = ttk.Treeview(self.trans_frame, columns=("Date", "Desc", "Category", "Amount"), show="headings")
        for col in ("Date", "Desc", "Category", "Amount"):
            self.tree.heading(col, text=col)
        self.tree.pack(fill=tk.BOTH, expand=1, padx=5, pady=5)

    def create_summary_frame(self):
        self.summary_var = tk.StringVar(value="Total: 0.00")
        summary_frame = tk.Frame(self.root, relief=tk.GROOVE, bd=1)
        summary_frame.pack(fill=tk.X, padx=5, pady=5)
        tk.Label(summary_frame, textvariable=self.summary_var, anchor=tk.E).pack(fill=tk.X)

    def add_transaction(self):
        date_str = self.date_entry.get()
        desc = self.desc_entry.get()
        category = self.category_var.get()
        amount_str = self.amount_entry.get()

        # Validation
        try:
            date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
        except Exception:
            messagebox.showerror("Invalid date", "Enter date as YYYY-MM-DD")
            return
        if not desc or not category:
            messagebox.showerror("Incomplete data", "Please fill all fields")
            return
        try:
            amount = float(amount_str)
        except ValueError:
            messagebox.showerror("Invalid amount", "Enter a numeric amount")
            return

        self.transactions.append((date_str, desc, category, f"{amount:.2f}"))
        self.tree.insert("", tk.END, values=(date_str, desc, category, f"{amount:.2f}"))
        self.update_summary()

    def delete_transaction(self):
        selected = self.tree.selection()
        if not selected:
            return
        if not messagebox.askyesno("Confirm Delete", "Delete selected transaction?"):
            return
        for sel in selected:
            self.tree.delete(sel)
        self.recompute_transactions()
        self.update_summary()

    def recompute_transactions(self):
        self.transactions = []
        for row in self.tree.get_children():
            vals = self.tree.item(row)["values"]
            self.transactions.append(tuple(vals))

    def clear_all(self):
        if messagebox.askyesno("Clear All?", "Clear all transactions?"):
            self.tree.delete(*self.tree.get_children())
            self.transactions.clear()
            self.update_summary()

    def export_transactions(self):
        file = filedialog.asksaveasfilename(defaultextension=".csv",
                                            filetypes=[("CSV", "*.csv"), ("Text", "*.txt")],
                                            title="Export Transactions")
        if not file:
            return
        try:
            with open(file, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Date", "Description", "Category", "Amount"])
                writer.writerows(self.transactions)
            messagebox.showinfo("Exported", f"Transactions exported to {file}")
        except Exception as e:
            messagebox.showerror("Error", f"Export failed: {e}")

    def add_category(self):
        new_cat = simpledialog.askstring("Add Category", "Category name:")
        if new_cat:
            if new_cat not in self.categories:
                self.categories.append(new_cat)
                self.cat_listbox.insert(tk.END, new_cat)
                self.category_combo['values'] = self.categories

    def show_about(self):
        messagebox.showinfo("About", "Personal Expense Tracker\nBuilt with tkinter")

    def update_summary(self):
        total = sum(float(t[3]) for t in self.transactions)
        self.summary_var.set(f"Total Expenses: ₹{total:.2f}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTracker(root)
    root.mainloop()
