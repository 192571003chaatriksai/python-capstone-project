import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
import time
import datetime
import random


# ============================================================
# FRAUD DETECTION SYSTEM
# Python 3.14 + Tkinter Compatible
# ============================================================

FILE = "fraud_final_full.json"

# True = demo mode
# False = actual 1 hour account lock
DEMO_MODE = True


# ============================================================
# COLORS
# ============================================================

BG = "#0F172A"
SIDEBAR = "#111827"
CARD = "#1E293B"
CARD2 = "#334155"

WHITE = "#F8FAFC"
TEXT = "#CBD5E1"
MUTED = "#94A3B8"

BLUE = "#3B82F6"
GREEN = "#22C55E"
YELLOW = "#F59E0B"
RED = "#EF4444"
PURPLE = "#8B5CF6"
CYAN = "#06B6D4"


# ============================================================
# DEFAULT ACCOUNT DATA
# ============================================================

DEFAULT_DATA = {
    "username": "admin",
    "password": "1234",
    "pin": "1111",
    "transactions": [],
    "wrong_attempts": 0,
    "lock_time": 0,
    "fraud_count": 0
}


# ============================================================
# LOAD DATA
# ============================================================

if os.path.exists(FILE):

    try:

        with open(FILE, "r") as f:
            data = json.load(f)

        for key, value in DEFAULT_DATA.items():

            if key not in data:
                data[key] = value

    except Exception:

        data = DEFAULT_DATA.copy()

else:

    data = DEFAULT_DATA.copy()


# ============================================================
# SAVE DATA
# ============================================================

def save():

    try:

        with open(FILE, "w") as f:
            json.dump(data, f, indent=4)

    except Exception as e:

        messagebox.showerror(
            "Save Error",
            f"Unable to save data:\n{e}"
        )


# ============================================================
# MAIN WINDOW
# ============================================================

root = tk.Tk()

root.title("Fraud Detection System")

root.geometry("1200x720")

root.minsize(1000, 650)

root.configure(bg=BG)


# ============================================================
# TKINTER STYLE
# ============================================================

style = ttk.Style()

try:
    style.theme_use("clam")
except:
    pass


style.configure(
    "Treeview",
    background=CARD,
    foreground=WHITE,
    fieldbackground=CARD,
    rowheight=36,
    borderwidth=0,
    font=("Arial", 10)
)


style.configure(
    "Treeview.Heading",
    background=CARD2,
    foreground=WHITE,
    font=("Arial", 10, "bold"),
    padding=10
)


style.map(
    "Treeview",
    background=[
        ("selected", BLUE)
    ],
    foreground=[
        ("selected", WHITE)
    ]
)


style.configure(
    "TCombobox",
    fieldbackground=CARD2,
    background=CARD2,
    foreground=WHITE
)


style.configure(
    "TProgressbar",
    troughcolor=CARD2,
    background=BLUE,
    thickness=12
)


# ============================================================
# CLEAR SCREEN
# ============================================================

def clear_window():

    for widget in root.winfo_children():
        widget.destroy()


# ============================================================
# BUTTON CREATOR
# ============================================================

def create_button(
    parent,
    text,
    command,
    color=BLUE,
    width=18
):

    button = tk.Button(

        parent,

        text=text,

        command=command,

        width=width,

        bg=color,

        fg=WHITE,

        activebackground=color,

        activeforeground=WHITE,

        relief="flat",

        bd=0,

        cursor="hand2",

        font=("Arial", 10, "bold"),

        padx=10,

        pady=10
    )

    return button


# ============================================================
# CARD CREATOR
# ============================================================

def create_card(
    parent,
    title,
    value,
    color,
    row,
    column
):

    frame = tk.Frame(

        parent,

        bg=CARD,

        highlightbackground="#334155",

        highlightthickness=1
    )

    frame.grid(

        row=row,

        column=column,

        padx=8,

        pady=8,

        sticky="nsew"
    )

    parent.grid_columnconfigure(
        column,
        weight=1
    )

    tk.Label(

        frame,

        text=title,

        bg=CARD,

        fg=MUTED,

        font=("Arial", 9)
    ).pack(

        anchor="w",

        padx=18,

        pady=(16, 4)
    )

    tk.Label(

        frame,

        text=value,

        bg=CARD,

        fg=color,

        font=("Arial", 22, "bold")
    ).pack(

        anchor="w",

        padx=18,

        pady=(0, 16)
    )

    return frame


# ============================================================
# LOGIN SCREEN
# ============================================================

def login_screen():

    clear_window()

    # --------------------------------------------------------
    # MAIN CONTAINER
    # --------------------------------------------------------

    main = tk.Frame(
        root,
        bg=BG
    )

    main.pack(
        fill="both",
        expand=True
    )


    # --------------------------------------------------------
    # LEFT SIDE
    # --------------------------------------------------------

    left = tk.Frame(

        main,

        bg=SIDEBAR,

        width=480
    )

    left.pack(

        side="left",

        fill="y"
    )

    left.pack_propagate(False)


    # Logo
    tk.Label(

        left,

        text="F",

        bg=SIDEBAR,

        fg=BLUE,

        font=("Arial", 80, "bold")
    ).pack(

        pady=(100, 0)
    )


    tk.Label(

        left,

        text="FRAUD",

        bg=SIDEBAR,

        fg=WHITE,

        font=("Arial", 32, "bold")
    ).pack()


    tk.Label(

        left,

        text="DETECTION SYSTEM",

        bg=SIDEBAR,

        fg=BLUE,

        font=("Arial", 17, "bold")
    ).pack()


    tk.Label(

        left,

        text="Secure  |  Smart  |  Reliable",

        bg=SIDEBAR,

        fg=MUTED,

        font=("Arial", 11)
    ).pack(

        pady=15
    )


    # Security information
    info = tk.Frame(
        left,
        bg=SIDEBAR
    )

    info.pack(
        pady=35
    )


    features = [
        "Real-time transaction monitoring",
        "Risk score based fraud detection",
        "OTP verification",
        "Transaction history",
        "Fraud analytics"
    ]


    for item in features:

        tk.Label(

            info,

            text="+  " + item,

            bg=SIDEBAR,

            fg=TEXT,

            font=("Arial", 10)
        ).pack(

            anchor="w",

            pady=6
        )


    # --------------------------------------------------------
    # RIGHT LOGIN AREA
    # --------------------------------------------------------

    right = tk.Frame(

        main,

        bg=BG
    )

    right.pack(

        side="right",

        fill="both",

        expand=True
    )


    box = tk.Frame(

        right,

        bg=CARD,

        highlightbackground="#334155",

        highlightthickness=1
    )

    box.place(

        relx=0.5,

        rely=0.5,

        anchor="center",

        width=410,

        height=440
    )


    tk.Label(

        box,

        text="Welcome Back",

        bg=CARD,

        fg=WHITE,

        font=("Arial", 24, "bold")
    ).pack(

        pady=(45, 5)
    )


    tk.Label(

        box,

        text="Sign in to access your account",

        bg=CARD,

        fg=MUTED,

        font=("Arial", 10)
    ).pack(

        pady=(0, 30)
    )


    # Username
    tk.Label(

        box,

        text="USERNAME",

        bg=CARD,

        fg=TEXT,

        font=("Arial", 9, "bold")
    ).pack(

        anchor="w",

        padx=45
    )


    username = tk.Entry(

        box,

        bg=CARD2,

        fg=WHITE,

        insertbackground=WHITE,

        relief="flat",

        font=("Arial", 11)
    )

    username.pack(

        fill="x",

        padx=45,

        ipady=11,

        pady=(6, 20)
    )


    # Password
    tk.Label(

        box,

        text="PASSWORD",

        bg=CARD,

        fg=TEXT,

        font=("Arial", 9, "bold")
    ).pack(

        anchor="w",

        padx=45
    )


    password = tk.Entry(

        box,

        show="*",

        bg=CARD2,

        fg=WHITE,

        insertbackground=WHITE,

        relief="flat",

        font=("Arial", 11)
    )

    password.pack(

        fill="x",

        padx=45,

        ipady=11,

        pady=(6, 25)
    )


    # Login function
    def login():

        if (

            username.get() == data["username"]

            and

            password.get() == data["password"]

        ):

            pin_screen()

        else:

            messagebox.showerror(

                "Login Failed",

                "Invalid username or password."
            )


    create_button(

        box,

        "LOGIN",

        login,

        BLUE,

        20
    ).pack()


    tk.Label(

        box,

        text="Default Username: admin",

        bg=CARD,

        fg=MUTED,

        font=("Arial", 9)
    ).pack(

        pady=(20, 2)
    )


    tk.Label(

        box,

        text="Default Password: 1234",

        bg=CARD,

        fg=MUTED,

        font=("Arial", 9)
    ).pack()


# ============================================================
# PIN SCREEN
# ============================================================

def pin_screen():

    clear_window()

    container = tk.Frame(

        root,

        bg=BG
    )

    container.pack(

        fill="both",

        expand=True
    )


    box = tk.Frame(

        container,

        bg=CARD,

        highlightbackground="#334155",

        highlightthickness=1
    )

    box.place(

        relx=0.5,

        rely=0.5,

        anchor="center",

        width=420,

        height=420
    )


    tk.Label(

        box,

        text="SECURITY",

        bg=CARD,

        fg=BLUE,

        font=("Arial", 15, "bold")
    ).pack(

        pady=(40, 5)
    )


    tk.Label(

        box,

        text="Security Verification",

        bg=CARD,

        fg=WHITE,

        font=("Arial", 22, "bold")
    ).pack()


    tk.Label(

        box,

        text="Enter your 4-digit security PIN",

        bg=CARD,

        fg=MUTED,

        font=("Arial", 10)
    ).pack(

        pady=8
    )


    pin_entry = tk.Entry(

        box,

        show="*",

        bg=CARD2,

        fg=WHITE,

        insertbackground=WHITE,

        relief="flat",

        justify="center",

        font=("Arial", 20)
    )

    pin_entry.pack(

        padx=80,

        pady=25,

        fill="x",

        ipady=10
    )


    attempts_label = tk.Label(

        box,

        text="Attempts remaining: 3",

        bg=CARD,

        fg=MUTED,

        font=("Arial", 10)
    )

    attempts_label.pack()


    def verify_pin():

        now = time.time()


        # Check lock
        if now < data["lock_time"]:

            remaining = int(

                (data["lock_time"] - now) / 60
            )

            messagebox.showerror(

                "Account Locked",

                f"Account is locked.\n\n"
                f"Try again after {remaining} minutes."
            )

            return


        # Correct PIN
        if pin_entry.get() == data["pin"]:

            data["wrong_attempts"] = 0

            save()

            dashboard()

            return


        # Wrong PIN
        data["wrong_attempts"] += 1

        left = 3 - data["wrong_attempts"]

        attempts_label.config(

            text=f"Attempts remaining: {max(left, 0)}"
        )


        if data["wrong_attempts"] >= 3:

            if DEMO_MODE:

                messagebox.showwarning(

                    "Demo Mode",

                    "Account would be locked for 1 hour."
                )

                data["wrong_attempts"] = 0

            else:

                data["lock_time"] = now + 3600

                messagebox.showerror(

                    "Account Locked",

                    "Too many incorrect attempts.\n"
                    "Account locked for 1 hour."
                )

        else:

            messagebox.showerror(

                "Incorrect PIN",

                f"Wrong PIN.\n\n"
                f"Attempts remaining: {left}"
            )


        save()


    create_button(

        box,

        "VERIFY PIN",

        verify_pin,

        BLUE,

        20
    ).pack(

        pady=20
    )


    tk.Label(

        box,

        text="Default PIN: 1111",

        bg=CARD,

        fg=MUTED,

        font=("Arial", 9)
    ).pack()


# ============================================================
# DASHBOARD
# ============================================================

def dashboard():

    clear_window()


    # ========================================================
    # SIDEBAR
    # ========================================================

    sidebar = tk.Frame(

        root,

        bg=SIDEBAR,

        width=240
    )

    sidebar.pack(

        side="left",

        fill="y"
    )

    sidebar.pack_propagate(False)


    tk.Label(

        sidebar,

        text="FRAUD",

        bg=SIDEBAR,

        fg=WHITE,

        font=("Arial", 22, "bold")
    ).pack(

        pady=(35, 0)
    )


    tk.Label(

        sidebar,

        text="DETECTION SYSTEM",

        bg=SIDEBAR,

        fg=BLUE,

        font=("Arial", 9, "bold")
    ).pack(

        pady=(0, 30)
    )


    # Sidebar buttons
    def side_button(
        text,
        command
    ):

        button = tk.Button(

            sidebar,

            text=text,

            command=command,

            bg=SIDEBAR,

            fg=TEXT,

            activebackground=CARD,

            activeforeground=WHITE,

            relief="flat",

            bd=0,

            anchor="w",

            padx=25,

            pady=14,

            cursor="hand2",

            font=("Arial", 10)
        )

        button.pack(

            fill="x",

            pady=2
        )


    side_button(
        "Dashboard",
        dashboard
    )

    side_button(
        "Add Transaction",
        add_txn
    )

    side_button(
        "Transaction History",
        history
    )

    side_button(
        "Fraud Analytics",
        fraud_dashboard
    )


    tk.Frame(

        sidebar,

        bg=CARD2,

        height=1
    ).pack(

        fill="x",

        padx=20,

        pady=25
    )


    side_button(
        "Refresh Dashboard",
        dashboard
    )

    side_button(
        "Logout",
        login_screen
    )


    # ========================================================
    # MAIN CONTENT
    # ========================================================

    content = tk.Frame(

        root,

        bg=BG
    )

    content.pack(

        side="right",

        fill="both",

        expand=True
    )


    # ========================================================
    # HEADER
    # ========================================================

    header = tk.Frame(

        content,

        bg=BG
    )

    header.pack(

        fill="x",

        padx=30,

        pady=25
    )


    tk.Label(

        header,

        text="Dashboard",

        bg=BG,

        fg=WHITE,

        font=("Arial", 27, "bold")
    ).pack(

        side="left"
    )


    tk.Label(

        header,

        text=datetime.datetime.now().strftime(
            "%d %B %Y"
        ),

        bg=BG,

        fg=MUTED,

        font=("Arial", 10)
    ).pack(

        side="right",

        pady=10
    )


    # ========================================================
    # CALCULATE STATISTICS
    # ========================================================

    transactions = data["transactions"]

    total = len(transactions)


    fraud = sum(

        1

        for t in transactions

        if "FRAUD" in t["status"]
    )


    suspicious = sum(

        1

        for t in transactions

        if "SUSPICIOUS" in t["status"]
    )


    normal = sum(

        1

        for t in transactions

        if "NORMAL" in t["status"]
    )


    debit = sum(

        t["amount"]

        for t in transactions

        if t["type"] == "debit"
    )


    credit = sum(

        t["amount"]

        for t in transactions

        if t["type"] == "credit"
    )


    # ========================================================
    # STAT CARDS
    # ========================================================

    cards = tk.Frame(

        content,

        bg=BG
    )

    cards.pack(

        fill="x",

        padx=22
    )


    create_card(

        cards,

        "TOTAL TRANSACTIONS",

        str(total),

        BLUE,

        0,

        0
    )


    create_card(

        cards,

        "FRAUD DETECTED",

        str(fraud),

        RED,

        0,

        1
    )


    create_card(

        cards,

        "SUSPICIOUS",

        str(suspicious),

        YELLOW,

        0,

        2
    )


    create_card(

        cards,

        "NORMAL",

        str(normal),

        GREEN,

        0,

        3
    )


    # ========================================================
    # LOWER SECTION
    # ========================================================

    lower = tk.Frame(

        content,

        bg=BG
    )

    lower.pack(

        fill="both",

        expand=True,

        padx=30,

        pady=15
    )


    # ========================================================
    # RECENT TRANSACTIONS
    # ========================================================

    recent = tk.Frame(

        lower,

        bg=CARD
    )

    recent.pack(

        side="left",

        fill="both",

        expand=True,

        padx=(0, 10)
    )


    tk.Label(

        recent,

        text="Recent Transactions",

        bg=CARD,

        fg=WHITE,

        font=("Arial", 15, "bold")
    ).pack(

        anchor="w",

        padx=20,

        pady=20
    )


    table = ttk.Treeview(

        recent,

        columns=(

            "amount",

            "type",

            "location",

            "status"

        ),

        show="headings",

        height=9
    )


    table.heading(

        "amount",

        text="Amount"
    )

    table.heading(

        "type",

        text="Type"
    )

    table.heading(

        "location",

        text="Location"
    )

    table.heading(

        "status",

        text="Status"
    )


    table.column(
        "amount",
        width=100
    )

    table.column(
        "type",
        width=80
    )

    table.column(
        "location",
        width=100
    )

    table.column(
        "status",
        width=140
    )


    table.pack(

        fill="both",

        expand=True,

        padx=15,

        pady=(0, 15)
    )


    for t in transactions[-10:][::-1]:

        table.insert(

            "",

            "end",

            values=(

                f"Rs. {t['amount']:,.2f}",

                t["type"].upper(),

                t["location"],

                t["status"]
            )
        )


    # ========================================================
    # ACCOUNT SUMMARY
    # ========================================================

    summary = tk.Frame(

        lower,

        bg=CARD,

        width=280
    )

    summary.pack(

        side="right",

        fill="y",

        padx=(10, 0)
    )

    summary.pack_propagate(False)


    tk.Label(

        summary,

        text="Account Summary",

        bg=CARD,

        fg=WHITE,

        font=("Arial", 15, "bold")
    ).pack(

        anchor="w",

        padx=20,

        pady=20
    )


    tk.Label(

        summary,

        text="Total Credit",

        bg=CARD,

        fg=MUTED,

        font=("Arial", 9)
    ).pack(

        anchor="w",

        padx=20,

        pady=(10, 0)
    )


    tk.Label(

        summary,

        text=f"Rs. {credit:,.2f}",

        bg=CARD,

        fg=GREEN,

        font=("Arial", 20, "bold")
    ).pack(

        anchor="w",

        padx=20
    )


    tk.Label(

        summary,

        text="Total Debit",

        bg=CARD,

        fg=MUTED,

        font=("Arial", 9)
    ).pack(

        anchor="w",

        padx=20,

        pady=(25, 0)
    )


    tk.Label(

        summary,

        text=f"Rs. {debit:,.2f}",

        bg=CARD,

        fg=RED,

        font=("Arial", 20, "bold")
    ).pack(

        anchor="w",

        padx=20
    )


    balance = credit - debit


    tk.Label(

        summary,

        text="Available Balance",

        bg=CARD,

        fg=MUTED,

        font=("Arial", 9)
    ).pack(

        anchor="w",

        padx=20,

        pady=(25, 0)
    )


    tk.Label(

        summary,

        text=f"Rs. {balance:,.2f}",

        bg=CARD,

        fg=BLUE,

        font=("Arial", 22, "bold")
    ).pack(

        anchor="w",

        padx=20
    )


# ============================================================
# ADD TRANSACTION
# ============================================================

def add_txn():

    win = tk.Toplevel(root)

    win.title("Add Transaction")

    win.geometry("560x700")

    win.configure(bg=BG)

    win.resizable(False, False)


    tk.Label(

        win,

        text="Add New Transaction",

        bg=BG,

        fg=WHITE,

        font=("Arial", 23, "bold")
    ).pack(

        pady=(30, 5)
    )


    tk.Label(

        win,

        text="Enter transaction information",

        bg=BG,

        fg=MUTED,

        font=("Arial", 10)
    ).pack(

        pady=(0, 25)
    )


    form = tk.Frame(

        win,

        bg=CARD
    )

    form.pack(

        padx=40,

        fill="both",

        expand=True
    )


    # --------------------------------------------------------
    # AMOUNT
    # --------------------------------------------------------

    tk.Label(

        form,

        text="AMOUNT (Rs.)",

        bg=CARD,

        fg=TEXT,

        font=("Arial", 9, "bold")
    ).pack(

        anchor="w",

        padx=30,

        pady=(30, 5)
    )


    amt_e = tk.Entry(

        form,

        bg=CARD2,

        fg=WHITE,

        insertbackground=WHITE,

        relief="flat",

        font=("Arial", 11)
    )

    amt_e.pack(

        fill="x",

        padx=30,

        ipady=10
    )


    # --------------------------------------------------------
    # TYPE
    # --------------------------------------------------------

    tk.Label(

        form,

        text="TRANSACTION TYPE",

        bg=CARD,

        fg=TEXT,

        font=("Arial", 9, "bold")
    ).pack(

        anchor="w",

        padx=30,

        pady=(20, 5)
    )


    ttype = tk.StringVar(
        value="debit"
    )


    type_box = ttk.Combobox(

        form,

        textvariable=ttype,

        values=[
            "debit",
            "credit"
        ],

        state="readonly"
    )

    type_box.pack(

        fill="x",

        padx=30,

        ipady=5
    )


    # --------------------------------------------------------
    # CATEGORY
    # --------------------------------------------------------

    tk.Label(

        form,

        text="CATEGORY",

        bg=CARD,

        fg=TEXT,

        font=("Arial", 9, "bold")
    ).pack(

        anchor="w",

        padx=30,

        pady=(20, 5)
    )


    cat = tk.StringVar(
        value="food"
    )


    category_box = ttk.Combobox(

        form,

        textvariable=cat,

        values=[

            "food",

            "travel",

            "shopping",

            "education",

            "medical",

            "other"

        ],

        state="readonly"
    )

    category_box.pack(

        fill="x",

        padx=30,

        ipady=5
    )


    # --------------------------------------------------------
    # LOCATION
    # --------------------------------------------------------

    tk.Label(

        form,

        text="LOCATION",

        bg=CARD,

        fg=TEXT,

        font=("Arial", 9, "bold")
    ).pack(

        anchor="w",

        padx=30,

        pady=(20, 5)
    )


    loc = tk.StringVar(
        value="Chennai"
    )


    location_box = ttk.Combobox(

        form,

        textvariable=loc,

        values=[

            "Chennai",

            "Mumbai",

            "Delhi",

            "Bangalore",

            "Hyderabad",

            "Nellore"

        ],

        state="readonly"
    )

    location_box.pack(

        fill="x",

        padx=30,

        ipady=5
    )


    # ========================================================
    # SUBMIT
    # ========================================================

    def submit():

        # ----------------------------------------------------
        # VALIDATE AMOUNT
        # ----------------------------------------------------

        try:

            amt = float(
                amt_e.get()
            )

            if amt <= 0:
                raise ValueError

        except:

            messagebox.showerror(

                "Invalid Amount",

                "Please enter a valid amount."
            )

            return


        now = time.time()


        hour = datetime.datetime.now().hour


        score = 0

        reasons = []


        # ====================================================
        # FRAUD RULE 1
        # ====================================================

        if amt > 1000:

            score += 40

            reasons.append(
                "High transaction amount"
            )


        # ====================================================
        # FRAUD RULE 2
        # ====================================================

        if amt > 5000:

            score += 30

            reasons.append(
                "Very high transaction amount"
            )


        # ====================================================
        # FRAUD RULE 3
        # ====================================================

        if hour < 6 or hour >= 23:

            score += 20

            reasons.append(
                "Transaction at unusual time"
            )


        # ====================================================
        # FRAUD RULE 4
        # ====================================================

        if data["transactions"]:

            previous_location = (

                data["transactions"][-1]
                .get("location", "")
            )


            if loc.get() != previous_location:

                score += 20

                reasons.append(
                    "Location changed from previous transaction"
                )


        # ====================================================
        # CLASSIFICATION
        # ====================================================

        if score >= 50:

            status = "FRAUD"

        elif score >= 30:

            status = "SUSPICIOUS"

        else:

            status = "NORMAL"


        # ====================================================
        # ALERT
        # ====================================================

        if score > 0:

            reasons_text = ""

            for reason in reasons:

                reasons_text += (
                    "\n- " + reason
                )


            confirm = messagebox.askyesno(

                "Security Alert",

                f"Transaction Status: {status}\n\n"

                f"Risk Score: {score}/100\n"

                f"{reasons_text}\n\n"

                "Do you want to continue?"
            )


            if not confirm:

                return


        # ====================================================
        # OTP VERIFICATION
        # ====================================================

        if score >= 50:

            otp = random.randint(
                1000,
                9999
            )


            messagebox.showinfo(

                "OTP Verification",

                f"Your OTP is:\n\n"
                f"{otp}\n\n"
                "Demo OTP generated by the system.\n"
                "Never share OTP with anyone."
            )


            user_otp = simpledialog.askinteger(

                "OTP Verification",

                "Enter the 4-digit OTP:"
            )


            if user_otp != otp:

                messagebox.showerror(

                    "Transaction Failed",

                    "Incorrect OTP.\n\n"
                    "Transaction cancelled for security."
                )

                return


            data["fraud_count"] += 1


        # ====================================================
        # FRAUD LOCK
        # ====================================================

        if data["fraud_count"] >= 3:

            if DEMO_MODE:

                messagebox.showwarning(

                    "Demo Mode",

                    "Account would be locked because "
                    "multiple high-risk transactions were detected."
                )


                data["fraud_count"] = 0


            else:

                data["lock_time"] = now + 3600


                messagebox.showerror(

                    "Account Locked",

                    "Account has been locked for 1 hour."
                )


                save()

                return


        # ====================================================
        # CREATE TRANSACTION
        # ====================================================

        transaction = {

            "amount": amt,

            "type": ttype.get(),

            "category": cat.get(),

            "location": loc.get(),

            "time": now,

            "date":
                datetime.datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                ),

            "risk_score": score,

            "reasons": reasons,

            "status": status
        }


        # ====================================================
        # SAVE TRANSACTION
        # ====================================================

        data["transactions"].append(
            transaction
        )


        save()


        messagebox.showinfo(

            "Transaction Successful",

            f"Transaction completed successfully.\n\n"

            f"Status: {status}\n"

            f"Risk Score: {score}/100"
        )


        win.destroy()


    create_button(

        form,

        "COMPLETE TRANSACTION",

        submit,

        GREEN,

        25
    ).pack(

        pady=30
    )


# ============================================================
# TRANSACTION HISTORY
# ============================================================

def history():

    win = tk.Toplevel(root)

    win.title("Transaction History")

    win.geometry("1100x620")

    win.configure(bg=BG)


    tk.Label(

        win,

        text="Transaction History",

        bg=BG,

        fg=WHITE,

        font=("Arial", 24, "bold")
    ).pack(

        anchor="w",

        padx=30,

        pady=(25, 5)
    )


    tk.Label(

        win,

        text="All recorded transactions",

        bg=BG,

        fg=MUTED,

        font=("Arial", 10)
    ).pack(

        anchor="w",

        padx=30,

        pady=(0, 20)
    )


    frame = tk.Frame(

        win,

        bg=CARD
    )

    frame.pack(

        fill="both",

        expand=True,

        padx=30,

        pady=(0, 30)
    )


    columns = (

        "date",

        "amount",

        "type",

        "category",

        "location",

        "score",

        "status"
    )


    table = ttk.Treeview(

        frame,

        columns=columns,

        show="headings"
    )


    headings = {

        "date": "Date",

        "amount": "Amount",

        "type": "Type",

        "category": "Category",

        "location": "Location",

        "score": "Risk Score",

        "status": "Status"
    }


    widths = {

        "date": 150,

        "amount": 100,

        "type": 80,

        "category": 100,

        "location": 100,

        "score": 80,

        "status": 120
    }


    for column in columns:

        table.heading(

            column,

            text=headings[column]
        )


        table.column(

            column,

            width=widths[column]
        )


    scrollbar = ttk.Scrollbar(

        frame,

        orient="vertical",

        command=table.yview
    )


    table.configure(

        yscrollcommand=scrollbar.set
    )


    table.pack(

        side="left",

        fill="both",

        expand=True,

        padx=(15, 0),

        pady=15
    )


    scrollbar.pack(

        side="right",

        fill="y",

        padx=10,

        pady=15
    )


    for t in data["transactions"]:

        date = t.get(

            "date",

            datetime.datetime.fromtimestamp(
                t["time"]
            ).strftime(
                "%d-%m-%Y %H:%M:%S"
            )
        )


        score = t.get(
            "risk_score",
            0
        )


        table.insert(

            "",

            "end",

            values=(

                date,

                f"Rs. {t['amount']:,.2f}",

                t["type"].upper(),

                t["category"].title(),

                t["location"],

                score,

                t["status"]
            )
        )


# ============================================================
# FRAUD ANALYTICS
# ============================================================

def fraud_dashboard():

    win = tk.Toplevel(root)

    win.title("Fraud Analytics")

    win.geometry("900x680")

    win.configure(bg=BG)


    tk.Label(

        win,

        text="Fraud Analytics",

        bg=BG,

        fg=WHITE,

        font=("Arial", 25, "bold")
    ).pack(

        anchor="w",

        padx=35,

        pady=(30, 5)
    )


    tk.Label(

        win,

        text="Transaction risk analysis",

        bg=BG,

        fg=MUTED,

        font=("Arial", 10)
    ).pack(

        anchor="w",

        padx=35,

        pady=(0, 25)
    )


    transactions = data["transactions"]


    total = len(transactions)


    fraud = sum(

        1

        for t in transactions

        if t["status"] == "FRAUD"
    )


    suspicious = sum(

        1

        for t in transactions

        if t["status"] == "SUSPICIOUS"
    )


    normal = sum(

        1

        for t in transactions

        if t["status"] == "NORMAL"
    )


    fraud_percent = (

        fraud / total * 100

        if total

        else 0
    )


    # ========================================================
    # CARDS
    # ========================================================

    cards = tk.Frame(

        win,

        bg=BG
    )

    cards.pack(

        fill="x",

        padx=25
    )


    create_card(

        cards,

        "TOTAL",

        str(total),

        BLUE,

        0,

        0
    )


    create_card(

        cards,

        "FRAUD",

        str(fraud),

        RED,

        0,

        1
    )


    create_card(

        cards,

        "SUSPICIOUS",

        str(suspicious),

        YELLOW,

        0,

        2
    )


    create_card(

        cards,

        "NORMAL",

        str(normal),

        GREEN,

        0,

        3
    )


    # ========================================================
    # FRAUD RATE
    # ========================================================

    rate_frame = tk.Frame(

        win,

        bg=CARD
    )

    rate_frame.pack(

        fill="x",

        padx=35,

        pady=30
    )


    tk.Label(

        rate_frame,

        text="Overall Fraud Rate",

        bg=CARD,

        fg=WHITE,

        font=("Arial", 14, "bold")
    ).pack(

        anchor="w",

        padx=25,

        pady=(20, 5)
    )


    rate_color = (

        RED

        if fraud_percent > 20

        else GREEN
    )


    tk.Label(

        rate_frame,

        text=f"{fraud_percent:.1f}%",

        bg=CARD,

        fg=rate_color,

        font=("Arial", 32, "bold")
    ).pack(

        anchor="w",

        padx=25
    )


    progress = ttk.Progressbar(

        rate_frame,

        maximum=100,

        value=fraud_percent,

        mode="determinate"
    )


    progress.pack(

        fill="x",

        padx=25,

        pady=(10, 25)
    )


    # ========================================================
    # DETECTION RULES
    # ========================================================

    rules_frame = tk.Frame(

        win,

        bg=CARD
    )

    rules_frame.pack(

        fill="both",

        expand=True,

        padx=35,

        pady=(0, 30)
    )


    tk.Label(

        rules_frame,

        text="Fraud Detection Rules",

        bg=CARD,

        fg=WHITE,

        font=("Arial", 14, "bold")
    ).pack(

        anchor="w",

        padx=25,

        pady=20
    )


    rules = [

        "Amount above Rs. 1,000 -> +40 risk points",

        "Amount above Rs. 5,000 -> +30 additional points",

        "Transaction between 11 PM and 6 AM -> +20 points",

        "Different location from previous transaction -> +20 points",

        "Risk score 30 or above -> SUSPICIOUS",

        "Risk score 50 or above -> FRAUD",

        "High-risk transactions require OTP verification"
    ]


    for rule in rules:

        tk.Label(

            rules_frame,

            text="- " + rule,

            bg=CARD,

            fg=TEXT,

            font=("Arial", 10)
        ).pack(

            anchor="w",

            padx=35,

            pady=5
        )


# ============================================================
# START APPLICATION
# ============================================================

login_screen()

root.mainloop()