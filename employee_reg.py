from tkinter import *
import tkinter as tk
from datetime import datetime
import subprocess
import os
from subprocess import Popen

def gonext():
    root.destroy()
    subprocess.call(["python", 'emptax_calc.py'])

def goback():
    root.destroy()
    subprocess.call(["python", 'page2.py'])

def clear():
      e1.delete(0, tk.END)
      e2.delete(0, tk.END)
      e3.delete(0, tk.END)
      e4.delete(0, tk.END)
      e5.delete(0, tk.END)

 
root = tk.Tk()
#Size of the window
root.geometry('400x500')
root.config(bg = 'maroon')

#calling Label classes

frame1 = Frame(root, bg = "maroon")
Label(frame1, text = "Employee Registration", bg = "maroon", fg = "lemon chiffon", font = ("gadugi", 16, "bold")).grid(row = 0, column = 1, pady = 10)
Label(frame1, text = "Please fill in all employee details", bg = "maroon", fg = "navajo white", font = ("Helvetica", 14, "bold")).grid(row = 1, column = 1, pady = 10)
frame1.pack()


#about us, employee login, add item, logout

frame2 = Frame(root, bg = 'maroon')
Label(frame2, text = "", bg = 'maroon', fg = 'Red').grid(row = 0, sticky = W, pady = 5)
Label(frame2, text = "Employee Name        ", bg = 'maroon', fg = 'gold', font = ("gadugi", 9, "bold")).grid(row = 2, sticky = W, pady = 5)
Label(frame2, text = "Employee ID          ", bg = 'maroon', fg = 'gold', font = ("gadugi", 9, "bold")).grid(row = 4, sticky = W, pady = 5)
Label(frame2, text = "Department           ", bg = 'maroon', fg = 'gold', font = ("gadugi", 9, "bold")).grid(row = 6, sticky = W, pady = 5)
Label(frame2, text = "Position             ", bg = 'maroon', fg = 'gold', font = ("gadugi", 9, "bold")).grid(row = 8, sticky = W, pady = 5)
Label(frame2, text = "Contact Number       ", bg = 'maroon', fg = 'gold', font = ("gadugi", 9, "bold")).grid(row = 10, sticky = W, pady = 5)
Label(frame2, text = "", bg = 'maroon', fg = 'Red').grid(row = 12, sticky = W, pady = 5)

frame2.pack()

#creating text boxes

e1 = Entry(frame2, bg = "navajo white")
e1.grid(row = 2, column = 1, sticky = E)

e2 = Entry(frame2, bg = "navajo white")
e2.grid(row = 4, column = 1, sticky = E)

e3 = Entry(frame2, bg = "navajo white")
e3.grid(row = 6, column = 1, sticky = E)

e4 = Entry(frame2, bg = "navajo white")
e4.grid(row = 8, column = 1, sticky = E)

e5 = Entry(frame2, bg = "navajo white")
e5.grid(row = 10, column = 1, sticky = E)

Button(frame2, text = "Clear", bg = "orange", fg = "maroon", font=("Trebuchet MS", 10, "bold"), command = clear).grid(row = 14, column = 0, padx = 5, pady = 10, sticky = W)
Button(frame2, text = "Submit", bg = "green yellow", fg = "black", font=("Trebuchet MS", 10, "bold")).grid(row = 14, column = 1, padx = 5,pady = 10, sticky = W)
Button(frame2, text = "Home", bg = "orange", fg = "maroon", font=("Trebuchet MS", 10, "bold"), command = goback).grid(row = 14, column = 2, padx = 5, pady = 10, sticky = E)
Button(frame2, text = "Next", bg = "orange", fg = "black", font=("Trebuchet MS", 10, "bold"), command = gonext).grid(row = 16, column = 1, padx = 5,pady = 10, sticky = W)

frame2.pack()

tk.mainloop() 
