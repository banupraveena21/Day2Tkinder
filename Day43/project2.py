# STUDENT INFORMATION MANAGER

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv

class StudentManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Information Manager")
        self.students = []  # list of dicts

        self._build_menu()
        self._build_toolbar()
        self._build_panedview()
        self._build_form_frame()
        self._build_detail_frame()

    def _build_menu(self):
        menubar = tk.Menu(self.root)
        file_menu = tk.Menu(menubar, tearoff=False)
        file_menu.add_command(label="Open...", command=self.load_students)
        file_menu.add_command(label="Save...", command=self.save_students)
        menubar.add_cascade(label="File", menu=file_menu)

        edit_menu = tk.Menu(menubar, tearoff=False)
        edit_menu.add_command(label="Add Student", command=self.add_student)
        edit_menu.add_command(label="Delete Student", command=self.delete_student)
        menubar.add_cascade(label="Edit", menu=edit_menu)

        help_menu = tk.Menu(menubar, tearoff=False)
        help_menu.add_command(label="About", command=self._show_about)
        menubar.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menubar)

    def _build_toolbar(self):
        toolbar = tk.Frame(self.root, bd=1, relief=tk.RAISED)
        tk.Button(toolbar, text="Add Student", command=self.add_student).pack(side=tk.LEFT, padx=2, pady=2)
        tk.Button(toolbar, text="Remove Student", command=self.delete_student).pack(side=tk.LEFT, padx=2, pady=2)
        toolbar.pack(side=tk.TOP, fill=tk.X)

    def _build_panedview(self):
        pw = tk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        pw.pack(fill=tk.BOTH, expand=1)

        self.list_frame = tk.Frame(pw)
        pw.add(self.list_frame, minsize=200)

        self.detail_frame = tk.Frame(pw)
        pw.add(self.detail_frame, minsize=300)

        # Populate listbox with scrollbar
        tk.Label(self.list_frame, text="Students").pack(anchor="w")
        self.student_list = tk.Listbox(self.list_frame)
        self.student_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=1)
        scrollbar = tk.Scrollbar(self.list_frame, command=self.student_list.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.student_list.config(yscrollcommand=scrollbar.set)
        self.student_list.bind("<<ListboxSelect>>", self._on_select)

    def _build_form_frame(self):
        form = tk.LabelFrame(self.detail_frame, text="Add New Student")
        form.pack(fill=tk.X, padx=5, pady=5)

        tk.Label(form, text="ID:").grid(row=0, column=0, sticky=tk.E)
        tk.Label(form, text="Name:").grid(row=1, column=0, sticky=tk.E)
        tk.Label(form, text="Age:").grid(row=2, column=0, sticky=tk.E)

        self.id_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.age_var = tk.StringVar()

        tk.Entry(form, textvariable=self.id_var).grid(row=0, column=1, padx=5, pady=2)
        tk.Entry(form, textvariable=self.name_var).grid(row=1, column=1, padx=5, pady=2)
        tk.Entry(form, textvariable=self.age_var).grid(row=2, column=1, padx=5, pady=2)

        tk.Button(form, text="Add", command=self.add_student).grid(row=3, column=0, columnspan=2, pady=5)

    def _build_detail_frame(self):
        dlg = tk.LabelFrame(self.detail_frame, text="Student Details")
        dlg.pack(fill=tk.BOTH, expand=1, padx=5, pady=5)

        self.detail_text = tk.Text(dlg, height=10, state="disabled")
        self.detail_text.pack(fill=tk.BOTH, expand=1)
        tk.Button(dlg, text="Edit", command=self.edit_student_info).pack(pady=5)

    def add_student(self):
        sid = self.id_var.get().strip()
        name = self.name_var.get().strip()
        age = self.age_var.get().strip()

        if not (sid and name and age):
            messagebox.showerror("Missing Information", "Please fill all fields.")
            return
        for s in self.students:
            if s["ID"] == sid:
                messagebox.showerror("Duplicate ID", "Student ID already exists.")
                return
        self.students.append({"ID": sid, "Name": name, "Age": age})
        self.student_list.insert(tk.END, f"{sid} — {name}")
        self._clear_form()

    def _clear_form(self):
        self.id_var.set("")
        self.name_var.set("")
        self.age_var.set("")

    def _on_select(self, event):
        if not self.student_list.curselection():
            return
        idx = self.student_list.curselection()[0]
        student = self.students[idx]
        info = f"ID: {student['ID']}\nName: {student['Name']}\nAge: {student['Age']}"
        self.detail_text.config(state="normal")
        self.detail_text.delete("1.0", tk.END)
        self.detail_text.insert(tk.END, info)
        self.detail_text.config(state="disabled")

    def delete_student(self):
        sel = self.student_list.curselection()
        if not sel:
            return
        if not messagebox.askyesno("Delete Student?", "Are you sure you want to delete the selected student?"):
            return
        idx = sel[0]
        self.student_list.delete(idx)
        del self.students[idx]
        self.detail_text.config(state="normal")
        self.detail_text.delete("1.0", tk.END)
        self.detail_text.config(state="disabled")

    def edit_student_info(self):
        sel = self.student_list.curselection()
        if not sel:
            return
        idx = sel[0]

        popup = tk.Toplevel(self.root)
        popup.title("Edit Student")

        tk.Label(popup, text="ID:").grid(row=0, column=0, sticky=tk.E)
        tk.Label(popup, text="Name:").grid(row=1, column=0, sticky=tk.E)
        tk.Label(popup, text="Age:").grid(row=2, column=0, sticky=tk.E)

        id_e = tk.Entry(popup)
        name_e = tk.Entry(popup)
        age_e = tk.Entry(popup)

        student = self.students[idx]
        id_e.insert(0, student["ID"])
        name_e.insert(0, student["Name"])
        age_e.insert(0, student["Age"])

        id_e.grid(row=0, column=1, padx=5, pady=2)
        name_e.grid(row=1, column=1, padx=5, pady=2)
        age_e.grid(row=2, column=1, padx=5, pady=2)

        def save_changes():
            new_id = id_e.get().strip()
            new_name = name_e.get().strip()
            new_age = age_e.get().strip()
            if not (new_id and new_name and new_age):
                messagebox.showerror("Missing Info", "All fields required.")
                return
            self.students[idx] = {"ID": new_id, "Name": new_name, "Age": new_age}
            self.student_list.delete(idx)
            self.student_list.insert(idx, f"{new_id} — {new_name}")
            popup.destroy()
            self._on_select(None)

        tk.Button(popup, text="Save", command=save_changes).grid(row=3, column=0, columnspan=2, pady=5)

    def load_students(self):
        path = filedialog.askopenfilename(title="Open Students File", filetypes=[("CSV", "*.csv"), ("Text", "*.txt")])
        if not path:
            return
        try:
            with open(path, newline="") as f:
                reader = csv.DictReader(f)
                self.students = list(reader)
            self.student_list.delete(0, tk.END)
            for s in self.students:
                self.student_list.insert(tk.END, f"{s['ID']} — {s['Name']}")
            self.detail_text.config(state="normal")
            self.detail_text.delete("1.0", tk.END)
            self.detail_text.config(state="disabled")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load students:\n{e}")

    def save_students(self):
        path = filedialog.asksaveasfilename(title="Save Students File", defaultextension=".csv", filetypes=[("CSV", "*.csv"), ("Text", "*.txt")])
        if not path:
            return
        try:
            with open(path, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["ID", "Name", "Age"])
                writer.writeheader()
                writer.writerows(self.students)
            messagebox.showinfo("Saved", f"Students saved to:\n{path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save students:\n{e}")

    def _show_about(self):
        messagebox.showinfo("About", "Student Information Manager\nBuilt with tkinter")

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManager(root)
    root.mainloop()
