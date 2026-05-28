from tkinter import *
import sqlite3
import tkinter as tk
import subprocess
from subprocess import Popen

root = tk.Tk()
root.geometry('500x500')
root.title("Registration Form")

Fullname = StringVar()
Email = StringVar()
var = IntVar()
c = StringVar()
java = IntVar()
python = IntVar()

def go_next():
    root.destroy()
    subprocess.call(['python', 'pms.py'])
    
def go_home():
    root.destroy()
    subprocess.call(['python', 'page2.py'])

def database():
    fullname = Fullname.get()
    email = Email.get()
    gender = var.get()
    country = c.get()

    program = ''
    if java.get() == 1 and python.get() == 1:
        program = 'java and python'
    elif java.get() == 1:
        program = 'java'
    elif python.get() == 1:
        program = 'python'


    con = sqlite3.connect('Form1.db')
    with con:
        cur = con.cursor() 
        cur.execute('CREATE TABLE IF NOT EXISTS Feedback (Fullname TEXT, Email TEXT, Gender TEXT, Country TEXT, Programming TEXT)')
        cur.execute('INSERT INTO Feedback (Fullname, Email, Gender, Country, Programming ) VALUES (?, ?, ?, ?, ?)',(fullname,email,gender, country, program) )
        con.commit()

label_0 = Label(root, text = "Regsitration Form", width = 20, font = ("bold", 20))
label_0.place(x = 90, y = 53)

label_1 = Label(root, text = "Full Name", width = 20, font = ("bold", 10))
label_1.place(x = 80, y = 130)

entry_1 = Entry(root, textvar = Fullname)
entry_1.place(x = 240, y = 130)

label_2 = Label(root, text = "Email", width = 20, font = ("bold", 10))
label_2.place(x = 68, y = 180)

entry_2 = Entry(root, textvar = Email)
entry_2.place(x = 240, y = 180)

label_3 = Label(root, text = "Gender", width = 20, font = ("bold", 10))
label_3.place(x = 70, y = 230)

Radiobutton(root, text = "Male", padx = 5, variable = var, value = 0).place(x = 235, y = 230)
Radiobutton(root, text = "Female", padx = 20, variable = var, value = 1).place(x = 290, y = 230)

label_4 = Label(root, text = "Country", width = 20, font = ("bold", 10))
label_4.place(x = 70, y = 280)

list1 = ['Canada', 'India', 'UK', 'Nepal', 'Iceland', 'South Africa']

droplist = OptionMenu(root, c, *list1) #*list means take the entire list
droplist.config(width = 15, bg = 'cyan')
c.set('Select your country')
droplist.place(x = 240, y = 280)

label_5 = Label(root, text = "Programming", width = 20, font = ("bold", 10))
label_5.place(x = 85, y = 330)
var2 = IntVar()

Checkbutton(root, text = "Java", variable = java). place(x = 235, y = 330)
Checkbutton(root, text = "Python", variable = python). place(x = 290, y = 330)

Button(root, text = 'Submit', width = 20, bg = "brown", fg = 'white', command = database). place(x = 180, y = 380) 
Button(root, text = 'Next', width = 10, bg = "grey", fg = 'white', command = go_next). place(x = 110, y = 430) 
Button(root, text = 'Return to Home', width = 15, bg = "grey", fg = 'white', command = go_home). place(x = 300, y = 430) 

root.mainloop()

