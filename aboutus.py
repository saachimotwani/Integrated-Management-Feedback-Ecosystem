
from tkinter import *
import tkinter as tk
from datetime import datetime
import subprocess
import os
from subprocess import Popen

def gonext():
    root.destroy()
    subprocess.call(["python", 'employee_reg.py'])

def goback():
    root.destroy()
    subprocess.call(["python", 'page2.py'])
 
root = tk.Tk()
#Size of the window
root.geometry('400x400')
root.config(bg = 'cadet blue')

#calling Label classes

frame1 = Frame(root, bg = "cadet blue")
Label(frame1, text = "About Us", bg = "cadet blue", fg = "blue4", font = ("Segoe UI", 12, "bold")).grid(row = 0, column = 1, pady = 10)
Label(frame1, text = "", bg = "cadet blue", fg = "lemon chiffon", font = ("Segoe UI", 11)).grid(row = 1, column = 1)
Label(frame1, text = "Employee Management System", bg = "cadet blue", fg = "navy", font = ("Segoe UI", 16, "bold")).grid(row = 2, column = 1, pady = 10)
Label(frame1, text='Welcome to our Employee Interface!', bg = "cadet blue", fg = "lemon chiffon", font = ("Segoe UI", 12, "bold")).grid(row = 3, column = 1, pady = 10)
Label(frame1, text = 'Our system helps you manage \nyour profile and track your activities.\n', bg = "cadet blue", fg = "lemon chiffon", font = ("Segoe UI", 12, "bold")).grid(row = 4, column = 1, pady = 10)

frame1.pack()

#Employee Management System
#about us, employee login, add item, logout

frame2 = Frame(root, bg = 'cadet blue')

Label(frame1, text = "", bg = "cadet blue", fg = "lemon chiffon", font = ("Segoe UI", 11)).grid(row = 6, column = 1)

Button(frame2, text = "Return to Home", bg = "medium aquamarine", fg = "midnight blue", font=("Segoe UI", 9, "bold"), command = goback).grid(row = 8, column = 0)
Button(frame2, text = "Next", bg = "medium aquamarine", fg = "midnight blue", font=("Segoe UI", 9, "bold"), command = gonext).grid(row = 10, column = 0, pady = 4)

frame2.pack()

tk.mainloop()
