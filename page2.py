from tkinter import *
import tkinter as tk
from datetime import datetime
import subprocess
import os
from subprocess import Popen

def go_aboutus():
    root.destroy()
    subprocess.call(["python", 'aboutus.py'])

def go_emplogin():
    root.destroy()
    subprocess.call(["python", 'employee_reg.py'])

def go_additem():
    root.destroy()
    subprocess.call(["python", 'emptax_calc.py'])

def go_feedback():
    root.destroy()
    subprocess.call(["python", 'feed.py'])

def go_registration():
    root.destroy()
    subprocess.call(["python", 'Registrationform2.py'])

def go_pms():
    root.destroy()
    subprocess.call(["python", 'pms.py'])

def go_oms():
    root.destroy()
    subprocess.call(["python", 'product_app.py'])
root = tk.Tk()
#Size of the window
root.geometry('400x600')
root.config(bg = 'medium violet red')

#calling Label classes

frame1 = Frame(root, bg = "medium violet red")
Label(frame1, text = "Welcome Guest!", bg = "medium violet red", fg = "lemon chiffon", font = ("Segoe UI", 18, "bold")).grid(row = 0, column = 1, pady = 40)
frame1.pack()

#about us, employee login, add item, logout

frame2 = Frame(root, bg = 'medium violet red')
Button(frame2, text = "About us", bg = "pale violet red", fg = "light yellow", font=("Segoe UI", 11, "bold"), command = go_aboutus).grid(row = 18, column = 0, pady = 10)
Button(frame2, text = "Employee Login", bg = "pale violet red", fg = "light yellow", font=("Segoe UI", 11, "bold"), command = go_emplogin).grid(row = 24, column = 0, pady = 10)
Button(frame2, text = "Add Item", bg = "pale violet red", fg = "light yellow", font=("Segoe UI", 11, "bold"), command = go_additem).grid(row = 30, column = 0, pady = 10)
Button(frame2, text = "Feedback", bg = "pale violet red", fg = "light yellow", font=("Segoe UI", 11, "bold"), command = go_feedback).grid(row = 36, column = 0, pady = 10)
Button(frame2, text = "Registration Form", bg = "pale violet red", fg = "light yellow", font=("Segoe UI", 11, "bold"), command = go_registration).grid(row = 40, column = 0, pady = 10)
Button(frame2, text = "Product Management System", bg = "pale violet red", fg = "light yellow", font=("Segoe UI", 11, "bold"), command = go_pms).grid(row = 44, column = 0, pady = 10)
Button(frame2, text = "Order Management System", bg = "pale violet red", fg = "light yellow", font=("Segoe UI", 11, "bold"), command = go_oms).grid(row = 48, column = 0, pady = 10)

Button(frame2, text = "Logout", bg = "firebrick", fg = "white", font=("Segoe UI", 11, "bold")).grid(row = 52, column = 0, pady = 30)

frame2.pack()

tk.mainloop()
