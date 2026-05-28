import customtkinter as ctk
import tkinter.messagebox as tkmb
import subprocess
from subprocess import Popen

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("400x400")
app.title("LOGIN PAGE PRODUCT ENTRY MANAGEMENT SYSTEM")

def login():
    username = "abcd"
    password = "00000"
    if user_entry.get() == username and user_pass.get() == password:
        tkmb.showinfo(title = "Login Successful", message = "You have logged in successfully")
        app.destroy()
        subprocess.call(["python", 'page2.py'])

    elif user_entry.get() == username and user_pass.get() != password:
        tkmb.showwarning(title = 'Wrong Password', message = 'Please check your Password')
    
    elif user_entry.get() != username and user_pass.get() == password:
            tkmb.showwarning(title = 'Wrong Username', message = 'Please check your Username')
    else:
         tkmb.showerror(title = "Login Failed", message = "Invalid Username and Password")
    
label = ctk.CTkLabel(app,text= "LOGIN PAGE")
label.pack(pady = 20)

frame = ctk.CTkFrame(master = app)
frame.pack(pady = 20, padx = 40, fill = 'both', expand = True)

label1 = ctk.CTkLabel(master = frame, text = 'Please login using your credentials')
label1.pack(pady = 12, padx = 10)

user_entry = ctk.CTkEntry(master = frame, placeholder_text = 'Enter your username here')
user_entry.pack(pady = 12, padx = 10)

user_pass = ctk.CTkEntry(master = frame, placeholder_text = 'Enter your password here', show = "*")
user_pass.pack(pady = 12, padx = 10)

button = ctk.CTkButton(master = frame, text = "Login", command = login)
button.pack(pady = 12, padx = 10)

checkbox = ctk.CTkCheckBox(master = frame, text = "Remember Me")
checkbox.pack(pady = 12, padx = 10)

app.mainloop()
