import tkinter as tk
from tkinter import messagebox

def submit_form():
    username = entry_username.get()
    password = entry_password.get()
    confirm_password = entry_confirm.get()

    if not username or not password or not confirm_password:
        messagebox.showwarning("Input Error", "All fields are required!")
    elif password != confirm_password:
        messagebox.showerror("Password Error", "Passwords do not match!")
    else:
        messagebox.showinfo("Success", f"Welcome, {username}!")

def clear_form():
    entry_username.delete(0, tk.END)
    entry_password.delete(0, tk.END)
    entry_confirm.delete(0, tk.END)


root = tk.Tk()
root.title("User Registration")
root.geometry("300x280")
root.config(bg="#f0f0f0")


label_username = tk.Label(root, text="Username:", bg="#f0f0f0")
label_username.pack(pady=5)
entry_username = tk.Entry(root, width=30)
entry_username.pack(pady=5)


label_password = tk.Label(root, text="Password:", bg="#f0f0f0")
label_password.pack(pady=5)
entry_password = tk.Entry(root, show="*", width=30)
entry_password.pack(pady=5)

label_confirm = tk.Label(root, text="Confirm Password:", bg="#f0f0f0")
label_confirm.pack(pady=5)
entry_confirm = tk.Entry(root, show="*", width=30)
entry_confirm.pack(pady=5)


frame_buttons = tk.Frame(root, bg="#f0f0f0")
frame_buttons.pack(pady=15)


btn_submit = tk.Button(frame_buttons, text="Submit", command=submit_form, bg="#4CAF50", fg="white", width=10)
btn_submit.grid(row=0, column=0, padx=5)


btn_clear = tk.Button(frame_buttons, text="Clear", command=clear_form, bg="#f44336", fg="white", width=10)
btn_clear.grid(row=0, column=1, padx=5)

root.mainloop()
