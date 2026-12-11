import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE_NAME = "phonebook.json"

# --- Theme ---
BLACK = "#080C10"
CARD = "#101820"
OCEAN = "#0F78BD"
OCEAN_DEEP = "#0A5E94"
OCEAN_GLOW = "#3AA8EA"
EDGE = "#1A2833"
TEXT = "#E6EEF4"
MUTED = "#7F93A3"
BTN = "#1385CF"
BTN_HOVER = "#2A9BE6"
BTN_DOWN = "#0A5E94"

FONT = ("Segoe UI", 10)
FONT_BOLD = ("Segoe UI", 10, "bold")
FONT_TITLE = ("Segoe UI", 18, "bold")


def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file)
    messagebox.showinfo("Saved", "Phonebook saved successfully!")


def bind_enter_to_next(event, next_widget):
    next_widget.focus_set()
    return "break"


def on_row_select(event):
    clear_entries()


# --- CRUD Functions ---
def add_contact():
    name = name_entry.get().strip()
    address = address_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()

    if not name or not phone:
        messagebox.showerror("Error", "Name and Phone Number are required!")
        return

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            messagebox.showerror("Error", "A contact with this name already exists!")
            return

    new_contact = {"name": name, "address": address, "phone": phone, "email": email}
    contacts.append(new_contact)
    refresh_table()
    clear_entries()
    save_data()


def retrieve_contact():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Warning", "Please select a contact from the list.")
        return

    values = tree.item(selected, "values")

    name_entry.delete(0, tk.END)
    name_entry.insert(0, values[0])

    address_entry.delete(0, tk.END)
    address_entry.insert(0, values[1])

    phone_entry.delete(0, tk.END)
    phone_entry.insert(0, values[2])

    email_entry.delete(0, tk.END)
    email_entry.insert(0, values[3])


def update_contact():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Warning", "Please select a contact from the list.")
        return

    old_name = tree.item(selected, "values")[0]
    new_name = name_entry.get().strip()
    new_address = address_entry.get().strip()
    new_phone = phone_entry.get().strip()
    new_email = email_entry.get().strip()

    if not new_name or not new_phone:
        messagebox.showerror("Error", "Name and Phone Number cannot be empty!")
        return

    for contact in contacts:
        if contact["name"] == old_name:
            contact["name"] = new_name
            contact["address"] = new_address
            contact["phone"] = new_phone
            contact["email"] = new_email
            break

    refresh_table()
    clear_entries()
    save_data()


def delete_contact():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Warning", "Please select a contact to delete.")
        return

    name = tree.item(selected, "values")[0]

    if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete '{name}'?"):
        global contacts
        contacts = [c for c in contacts if c["name"] != name]
        refresh_table()
        clear_entries()
        save_data()


def clear_entries():
    name_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)


def refresh_table():
    for row in tree.get_children():
        tree.delete(row)
    for i, contact in enumerate(contacts):
        tag = "even" if i % 2 == 0 else "odd"
        tree.insert("", tk.END, tags=(tag,), values=(
            contact.get("name", ""),
            contact.get("address", ""),
            contact.get("phone", ""),
            contact.get("email", "")
        ))


# --- Custom widgets (Labels behave consistently on Windows/macOS/Linux) ---
class FlatButton(tk.Label):
    def __init__(self, parent, text, command, width=15):
        super().__init__(
            parent, text=text, bg=BTN, fg="white", font=FONT_BOLD,
            width=width, pady=8, cursor="hand2"
        )
        self.command = command
        self.bind("<Enter>", lambda e: self.config(bg=BTN_HOVER))
        self.bind("<Leave>", lambda e: self.config(bg=BTN))
        self.bind("<ButtonPress-1>", lambda e: self.config(bg=BTN_DOWN))
        self.bind("<ButtonRelease-1>", self._release)

    def _release(self, event):
        self.config(bg=BTN_HOVER)
        if 0 <= event.x <= self.winfo_width() and 0 <= event.y <= self.winfo_height():
            self.command()


def make_entry(parent):
    return tk.Entry(
        parent, width=42, font=FONT, bg=BLACK, fg=TEXT,
        insertbackground=TEXT, relief="flat", bd=0,
        highlightthickness=2, highlightbackground=EDGE, highlightcolor=OCEAN_GLOW
    )


# --- Main Setup ---
root = tk.Tk()
root.title("Menu-Driven Phone Book")
root.geometry("900x640")
root.configure(bg=BLACK)

contacts = load_data()

# Menu Bar
menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Save Phonebook", command=save_data)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)
menu_bar.add_cascade(label="File", menu=file_menu)

help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(
    label="About",
    command=lambda: messagebox.showinfo("About", "Menu-Driven Phone Book v1.0")
)
menu_bar.add_cascade(label="Help", menu=help_menu)
root.config(menu=menu_bar)

# Header banner
header = tk.Frame(root, bg=OCEAN)
header.pack(fill="x")
tk.Label(header, text="Phone Book", font=FONT_TITLE, bg=OCEAN, fg="white").pack(
    anchor="w", padx=24, pady=(14, 0))
tk.Label(header, text="Keep your contacts tidy and close at hand.", font=FONT,
         bg=OCEAN, fg="#CFE8F7").pack(anchor="w", padx=24, pady=(0, 14))

# Input card
card_border = tk.Frame(root, bg=EDGE)
card_border.pack(pady=(18, 8), padx=24, fill="x")
input_frame = tk.Frame(card_border, bg=CARD, padx=20, pady=16)
input_frame.pack(padx=1, pady=1, fill="x")
input_frame.columnconfigure(1, weight=1)

tk.Label(input_frame, text="CONTACT DETAILS", font=("Segoe UI", 9, "bold"),
         bg=CARD, fg=OCEAN_GLOW).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

labels = ["Name", "Address", "Phone", "Email"]
entries = []
for i, text in enumerate(labels, start=1):
    tk.Label(input_frame, text=text, font=FONT, bg=CARD, fg=TEXT, width=9, anchor="w").grid(
        row=i, column=0, sticky="w", pady=5)
    entry = make_entry(input_frame)
    entry.grid(row=i, column=1, sticky="ew", pady=5, ipady=5)
    entries.append(entry)

name_entry, address_entry, phone_entry, email_entry = entries

message_label = tk.Label(
    input_frame,
    text="Note: If all entries are correct, press Enter on the Email field to add the contact",
    font=("Segoe UI", 9, "italic"),
    bg=CARD, fg=OCEAN_GLOW
)
message_label.grid(row=5, column=0, columnspan=2, pady=(14, 0))

# Bind Enter Key
name_entry.bind("<Return>", lambda event: bind_enter_to_next(event, address_entry))
address_entry.bind("<Return>", lambda event: bind_enter_to_next(event, phone_entry))
phone_entry.bind("<Return>", lambda event: bind_enter_to_next(event, email_entry))
email_entry.bind("<Return>", lambda event: add_contact())

# Button Frame
btn_frame = tk.Frame(root, bg=BLACK)
btn_frame.pack(pady=8)

buttons = [
    ("Add Contact", add_contact),
    ("Retrieve Selected", retrieve_contact),
    ("Update Selected", update_contact),
    ("Delete Selected", delete_contact),
    ("Clear Form", clear_entries),
]
for col, (text, cmd) in enumerate(buttons):
    FlatButton(btn_frame, text, cmd).grid(row=0, column=col, padx=5)

# Treeview styling
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Treeview", background=CARD, fieldbackground=CARD, foreground=TEXT,
    rowheight=30, font=FONT, borderwidth=0
)
style.configure(
    "Treeview.Heading", background=OCEAN_DEEP, foreground="white",
    font=FONT_BOLD, relief="flat", padding=(8, 8)
)
style.map("Treeview.Heading", background=[("active", OCEAN)])
style.map("Treeview", background=[("selected", OCEAN)], foreground=[("selected", "white")])
style.configure(
    "Vertical.TScrollbar", background=OCEAN, troughcolor=EDGE,
    bordercolor=EDGE, arrowcolor="white", relief="flat"
)
style.map("Vertical.TScrollbar", background=[("active", OCEAN_DEEP)])

# Treeview
tree_border = tk.Frame(root, bg=EDGE)
tree_border.pack(fill="both", expand=True, padx=24, pady=(8, 20))
tree_frame = tk.Frame(tree_border, bg=CARD)
tree_frame.pack(fill="both", expand=True, padx=1, pady=1)

tree_scroll = ttk.Scrollbar(tree_frame, orient="vertical")
tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)

tree = ttk.Treeview(tree_frame, columns=("Name", "Address", "Phone", "Email"),
                    show="headings", yscrollcommand=tree_scroll.set)
tree.heading("Name", text="Name", anchor="w")
tree.heading("Address", text="Address", anchor="w")
tree.heading("Phone", text="Phone Number", anchor="w")
tree.heading("Email", text="Email", anchor="w")

tree.column("Name", width=150, anchor="w")
tree.column("Address", width=230, anchor="w")
tree.column("Phone", width=120, anchor="w")
tree.column("Email", width=190, anchor="w")

tree.tag_configure("even", background=CARD)
tree.tag_configure("odd", background=EDGE)

tree.pack(fill="both", expand=True)
tree_scroll.config(command=tree.yview)

tree.bind("<<TreeviewSelect>>", on_row_select)

refresh_table()

root.mainloop()