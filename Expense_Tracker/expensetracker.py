import customtkinter as ctk
import json
import time
import threading

FILE = "expenses.json"

# ---------------- DATA ----------------
def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)


# ---------------- APP ----------------
class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Expense Tracker")
        self.geometry("600x500")
        ctk.set_appearance_mode("dark")

        self.expenses = load_data()

        self.main_frame = ctk.CTkFrame(self, fg_color="#0f0f14")
        self.main_frame.pack(fill="both", expand=True)

        # TITLE
        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="EXPENSE TRACKER",
            font=("Arial", 26, "bold"),
            text_color="#ff3b3b"
        )
        self.title_label.pack(pady=20)

        # MENU BUTTONS
        self.add_btn = ctk.CTkButton(
            self.main_frame,
            text="Add Expense",
            fg_color="#1c1c25",
            hover_color="#ff3b3b",
            command=self.open_add
        )
        self.add_btn.pack(pady=10)

        self.view_btn = ctk.CTkButton(
            self.main_frame,
            text="View Expenses",
            fg_color="#1c1c25",
            hover_color="#ff3b3b",
            command=self.open_view
        )
        self.view_btn.pack(pady=10)

        self.total_btn = ctk.CTkButton(
            self.main_frame,
            text="Total",
            fg_color="#1c1c25",
            hover_color="#ff3b3b",
            command=self.show_total
        )
        self.total_btn.pack(pady=10)

        # ---------------- ADD FRAME ----------------
        self.add_frame = ctk.CTkFrame(self, fg_color="#0f0f14")

        self.amount_entry = ctk.CTkEntry(self.add_frame, placeholder_text="Amount")
        self.amount_entry.pack(pady=10)

        self.category_entry = ctk.CTkEntry(self.add_frame, placeholder_text="Category")
        self.category_entry.pack(pady=10)

        self.save_btn = ctk.CTkButton(
            self.add_frame,
            text="Save",
            fg_color="#ff3b3b",
            command=self.save_expense
        )
        self.save_btn.pack(pady=10)

        self.back_btn1 = ctk.CTkButton(
            self.add_frame,
            text="Back",
            fg_color="#333",
            command=self.back_to_menu
        )
        self.back_btn1.pack(pady=5)

        # ---------------- VIEW FRAME ----------------
        self.view_frame = ctk.CTkFrame(self, fg_color="#0f0f14")

        self.textbox = ctk.CTkTextbox(self.view_frame, width=500, height=300)
        self.textbox.pack(pady=20)

        self.back_btn2 = ctk.CTkButton(
            self.view_frame,
            text="Back",
            fg_color="#333",
            command=self.back_to_menu
        )
        self.back_btn2.pack()

        # ---------------- TOTAL LABEL ----------------
        self.total_label = ctk.CTkLabel(
            self.main_frame,
            text="",
            font=("Arial", 20),
            text_color="#00ff99"
        )

    # ---------------- ANIMATION ----------------
    def fade_switch(self, hide, show):
        def animate():
            time.sleep(0.1)
            hide.pack_forget()
            show.pack(fill="both", expand=True)

        threading.Thread(target=animate).start()

    # ---------------- FUNCTIONS ----------------
    def open_add(self):
        self.fade_switch(self.main_frame, self.add_frame)

    def open_view(self):
        self.textbox.delete("1.0", "end")

        for e in self.expenses:
            self.textbox.insert("end", f"{e['category']} - ₱{e['amount']}\n")

        self.fade_switch(self.main_frame, self.view_frame)

    def show_total(self):
        total = sum(float(e["amount"]) for e in self.expenses)

        self.total_label.configure(text=f"TOTAL SPENT: ₱{total}")
        self.total_label.pack(pady=10)

    def back_to_menu(self):
        self.add_frame.pack_forget()
        self.view_frame.pack_forget()
        self.total_label.pack_forget()
        self.main_frame.pack(fill="both", expand=True)

    def save_expense(self):
        amount = self.amount_entry.get()
        category = self.category_entry.get()

        if amount and category:
            self.expenses.append({
                "amount": amount,
                "category": category
            })

            save_data(self.expenses)

            self.amount_entry.delete(0, "end")
            self.category_entry.delete(0, "end")

            self.save_btn.configure(text="Saved ✔")

            self.after(800, lambda: self.save_btn.configure(text="Save"))


# ---------------- RUN ----------------
app = App()
app.mainloop()