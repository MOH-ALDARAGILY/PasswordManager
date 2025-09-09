import json
import tkinter as tk
from tkinter import messagebox
from PIL import ImageTk, Image
from pathlib import Path
from password import Password
import pyperclip

FILE_NAME = "data.json"
EMAIL = "email@example.com"
IMAGE_PNG = "logo.png"
IMAGE_ICO = "logo.ico"

TITLE = "Password Manager"
X_PADDING = 20
Y_PADDING = 20


def create_data_file():
    if not Path(FILE_NAME).is_file():
        with open(FILE_NAME, "w") as _:
            pass


def reset_entries():
    website_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)
    email_entry.insert(tk.END, EMAIL)
    website_entry.focus()


def find_data():
    website = website_entry.get()
    if not website:
        messagebox.showerror(title="Missing field", message="Enter website")
    else:
        with open(FILE_NAME, "r") as file:
            try:
                data = json.load(file)
            except ValueError:
                message = "File is empty."
                messagebox.showerror("File error", message)
            else:
                if website not in data:
                    message = f"No data for {website}"
                    messagebox.showerror("Data error", message)
                else:
                    email = data[website]["email"]
                    password = data[website]["password"]
                    message = f"email/username: {email}"
                    message += "\n"
                    message += f"password: {password}"
                    message += "\n"
                    messagebox.showinfo(website, message)
            reset_entries()


def delete_copy_message():
    copy_lbl.config(text="")


def generate_password():
    password = Password()
    password = password.get_password()

    if password_entry.get():
        password_entry.delete(0, tk.END)

    password_entry.insert(tk.END, password)
    pyperclip.copy(password)

    copy_lbl.config(text="Password has been saved to your clipboard.")
    copy_lbl.after(5000, delete_copy_message)


def save_data():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    if not website:
        messagebox.showerror(title="Missing field", message="Enter website")
    elif not email:
        messagebox.showerror(title="Missing field", message="Enter email/username")
    elif not password:
        messagebox.showerror(title="Missing field", message="Enter password")
    else:
        message = f"email: {email}\n"
        message += f"password: {password}\n"
        message += "\n"
        message += "Data will be saved."

        is_ok = messagebox.askokcancel(title=website, message=message)
        if is_ok:
            reset_entries()
            with open(FILE_NAME, "r") as file:
                try:
                    data = json.load(file)
                except ValueError:
                    data = {website: {"email": email, "password": password}}
                else:
                    data.update({website: {"email": email, "password": password}})
                finally:
                    with open(FILE_NAME, "w") as _file:
                        json.dump(data, _file, indent=4)


create_data_file()

root = tk.Tk()

root.title(TITLE)
root.config(padx=X_PADDING, pady=Y_PADDING)

logo_img = Image.open(IMAGE_PNG)
LOGO_IMG_WIDTH, LOGO_IMG_HEIGHT = logo_img.size

logo_img.save(IMAGE_ICO)
root.iconbitmap(IMAGE_ICO)

logo_img = ImageTk.PhotoImage(logo_img)

logo_canvas = tk.Canvas(root)
logo_canvas.config(width=LOGO_IMG_WIDTH, height=LOGO_IMG_HEIGHT)
logo_canvas.create_image(LOGO_IMG_WIDTH / 2, LOGO_IMG_HEIGHT / 2, image=logo_img)
logo_canvas.pack()


password_fr = tk.Frame(root)
password_fr.pack()


website_lbl = tk.Label(password_fr)
website_lbl.config(text="Website")
website_lbl.grid(row=0, column=0, sticky=tk.W, padx=X_PADDING, pady=Y_PADDING * 0.1)

website_entry = tk.Entry(password_fr)
website_entry.grid(row=0, column=1, sticky=tk.EW, padx=X_PADDING)

website_btn = tk.Button(password_fr)
website_btn.config(text="Find", command=find_data)
website_btn.grid(row=0, column=2, sticky=tk.EW, padx=X_PADDING)


email_lbl = tk.Label(password_fr)
email_lbl.config(text="email/username")
email_lbl.grid(row=1, column=0, sticky=tk.W, padx=X_PADDING, pady=Y_PADDING * 0.1)

email_entry = tk.Entry(password_fr)
email_entry.config(width=60)
email_entry.grid(row=1, column=1, columnspan=2, sticky=tk.W, padx=X_PADDING)
email_entry.insert(tk.END, EMAIL)


password_lbl = tk.Label(password_fr)
password_lbl.config(text="Password")
password_lbl.grid(row=2, column=0, sticky=tk.W, padx=X_PADDING, pady=Y_PADDING * 0.1)

password_entry = tk.Entry(password_fr)
password_entry.grid(row=2, column=1, sticky=tk.EW, padx=X_PADDING)

password_btn = tk.Button(password_fr)
password_btn.config(text="Generate", command=generate_password)
password_btn.grid(row=2, column=2, sticky=tk.EW, padx=X_PADDING)

copy_lbl = tk.Label(password_fr)
copy_lbl.config(fg="green")
copy_lbl.grid(row=3, column=1, columnspan=3, sticky=tk.W, padx=X_PADDING)

save_btn = tk.Button(password_fr)
save_btn.config(text="OK", command=save_data)
save_btn.grid(
    row=4, column=1, columnspan=2, sticky=tk.EW, padx=X_PADDING, pady=Y_PADDING * 0.1
)

root.mainloop()
