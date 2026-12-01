"""Personal Expense Tracker using Tkinter and CSV."""
import csv
from pathlib import Path
from datetime import date
import tkinter as tk
from tkinter import ttk, messagebox

CSV_FILE = Path(__file__).with_name("expenses.csv")
CATEGORIES = ["Food", "Travel", "Education", "Shopping", "Other"]

class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Expense Tracker")
        self.root.geometry("800x560")
        self.build_ui()
        self.load_rows()
        self.update_total()

    def build_ui(self):
        tk.Label(self.root, text="PERSONAL EXPENSE TRACKER", font=("Arial", 20, "bold")).pack(pady=(16, 4))
        tk.Label(self.root, text="Record spending and understand where your money goes").pack(pady=(0, 14))

        form = tk.Frame(self.root)
        form.pack(fill="x", padx=18)
        tk.Label(form, text="Description").grid(row=0, column=0, sticky="w")
        tk.Label(form, text="Amount (₹)").grid(row=0, column=1, sticky="w", padx=8)
        tk.Label(form, text="Category").grid(row=0, column=2, sticky="w", padx=8)
        self.description = tk.Entry(form, width=28)
        self.amount = tk.Entry(form, width=14)
        self.category = ttk.Combobox(form, values=CATEGORIES, state="readonly", width=16)
        self.category.set("Food")
        self.description.grid(row=1, column=0, padx=(0, 8), pady=5, ipady=5)
        self.amount.grid(row=1, column=1, padx=8, pady=5, ipady=5)
        self.category.grid(row=1, column=2, padx=8, pady=5, ipady=5)
        tk.Button(form, text="Add expense", command=self.add_expense).grid(row=1, column=3, padx=8)

        columns = ("date", "description", "category", "amount")
        self.table = ttk.Treeview(self.root, columns=columns, show="headings", height=15)
        for col, label, width in [
            ("date", "Date", 110), ("description", "Description", 330),
            ("category", "Category", 150), ("amount", "Amount (₹)", 130)
        ]:
            self.table.heading(col, text=label)
            self.table.column(col, width=width, anchor="center" if col != "description" else "w")
        self.table.pack(fill="both", expand=True, padx=18, pady=15)

        bottom = tk.Frame(self.root)
        bottom.pack(fill="x", padx=18, pady=(0, 16))
        self.total_label = tk.Label(bottom, text="Total: ₹0.00", font=("Arial", 14, "bold"))
        self.total_label.pack(side="left")
        tk.Button(bottom, text="Delete selected", command=self.delete_selected).pack(side="right")

    def read_csv(self):
        if not CSV_FILE.exists():
            return []
        with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))

    def write_csv(self, rows):
        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["date", "description", "category", "amount"])
            writer.writeheader()
            writer.writerows(rows)

    def load_rows(self):
        for row in self.read_csv():
            self.table.insert("", "end", values=(row["date"], row["description"], row["category"], row["amount"]))

    def add_expense(self):
        description = self.description.get().strip()
        try:
            amount = float(self.amount.get())
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid amount", "Enter an amount greater than zero.")
            return
        if not description:
            messagebox.showinfo("Missing description", "Enter what the expense was for.")
            return
        rows = self.read_csv()
        row = {"date": date.today().isoformat(), "description": description,
               "category": self.category.get(), "amount": f"{amount:.2f}"}
        rows.append(row)
        self.write_csv(rows)
        self.table.insert("", "end", values=(row["date"], row["description"], row["category"], row["amount"]))
        self.description.delete(0, tk.END)
        self.amount.delete(0, tk.END)
        self.update_total()

    def delete_selected(self):
        selected = self.table.selection()
        if not selected:
            messagebox.showinfo("Select expense", "Select an expense to delete.")
            return
        values_to_remove = [self.table.item(item, "values") for item in selected]
        rows = self.read_csv()
        for values in values_to_remove:
            target = list(values)
            for index, row in enumerate(rows):
                if [row["date"], row["description"], row["category"], row["amount"]] == target:
                    rows.pop(index)
                    break
        self.write_csv(rows)
        for item in selected:
            self.table.delete(item)
        self.update_total()

    def update_total(self):
        total = sum(float(row["amount"]) for row in self.read_csv())
        self.total_label.config(text=f"Total: ₹{total:,.2f}")

if __name__ == "__main__":
    root = tk.Tk()
    ExpenseTracker(root)
    root.mainloop()
