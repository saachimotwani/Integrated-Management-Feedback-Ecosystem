from tkinter import *
import tkinter as tk
from datetime import datetime
import subprocess
import sqlite3
from tkinter import ttk
from PIL import Image, ImageTk

def home():
    a.destroy()
    subprocess.call(['python', 'page2.py'])

def NEXT():
    Name = str(e1.get())
    ID = str(e2.get())
    FB = str(e3.get())
    with open("feedback.txt", 'a') as f:
        f.write('\n' + Name + ', ' + ID + ', ' + FB + ', ' + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

def CLOSE():
    a.destroy()
    subprocess.call(['python', 'Registrationform2.py'])
    

def DBs():
    CN = CName.get()
    CE = CID.get()
    CR = CF.get()
    e1.delete(0, tk.END)
    e2.delete(0, tk.END)
    e3.delete(0, tk.END)
    con = sqlite3.connect('Form.db') #does this create a new database everytime
    with con:
        cur = con.cursor() #what is cursor
        cur.execute('CREATE TABLE IF NOT EXISTS Feedback (Name TEXT, Email TEXT, FB TEXT)')
        cur.execute('INSERT INTO Feedback (Name, Email, FB) VALUES (?, ?, ?)',(CN,CE,CR) )
        con.commit() #what is commit 

def load_data():
    for item in tree.get_children():
        tree.delete(item)
    con = sqlite3.connect('Form.db') #con is connection (connection between python and sql)
    with con:
        cur = con.cursor()
        cur.execute('SELECT * FROM Feedback' )
        rows = cur.fetchall()
        for row in rows:
            tree.insert("", tk.END, values = row)
a = tk.Tk()
a.geometry('800x700')
a.resizable(False, False)

bg_image = Image.open(r"abc.jpg")
bg_image = bg_image.resize((800,700), Image.Resampling.LANCZOS) #what is resampling doing
bg_photo = ImageTk.PhotoImage(bg_image)

canvas = Canvas(width = 800, height = 700)
canvas.pack(fill = "both", expand = True)
canvas.create_image(0,0, image = bg_photo, anchor = "nw") #what is nw

CName = tk.StringVar()
CID = tk.StringVar()
CF = tk.StringVar()

tree = ttk.Treeview(a,columns=("Customer Name", "Customer Email ID", "Customer Feedback"), show = "headings")
tree.column("Customer Name", width = 120, anchor = "center")
tree.column("Customer Email ID", width = 150, anchor = "center")
tree.column("Customer Feedback", width = 80, anchor = "center")


tree.heading("Customer Name", text = "Customer Name")
tree.heading("Customer Email ID", text ="Customer Email ID")
tree.heading("Customer Feedback", text ="Customer Feedback")

tree.place(x = 100, y = 500, width = 580, height = 150)

frame1 = Frame(a, bg = "dark salmon")
Label(frame1, text = "Customer Feedback Page:", bg = "dark salmon", fg = "white", font = ("Arial", 14, "bold")).grid(row = 0, column = 0, sticky = E, pady = 5, padx = 10)

frame2 = Frame(a, bg = "burlywood1")
Label(frame2, text = "Customer Name:", bg = "burlywood1", fg = "violet red", font = ("gadugi", 14, "bold")).grid(row = 0, column = 0, sticky = E, pady = 5, padx = 10)
Label(frame2, text = "Customer Email ID:", bg = "burlywood1", fg = "violet red", font = ("gadugi", 14, "bold")).grid(row = 1, column = 0, sticky = E, pady = 5, padx = 10)
Label(frame2, text = "Customer Feedback:", bg = "burlywood1", fg = "violet red", font = ("gadugi", 14, "bold")).grid(row = 2, column = 0, sticky = E, pady = 5, padx = 10)

e1 = Entry(frame2, textvar = CName, fg = "black" ,bg = "#fafafa", font = ("Arial", 14))
e2 = Entry(frame2, textvar = CID, fg = "black" ,bg = "#fafafa", font = ("Arial", 14))
e3 = Entry(frame2, textvar = CF, fg = "black" ,bg = "#fafafa", font = ("Arial", 14))

e1.grid(row = 0, column = 1, pady = 5)
e2.grid(row = 1, column = 1, pady = 5)
e3.grid(row = 2, column = 1, pady = 5)

Button(frame2, text = "Submit", bg = "light salmon", fg = "white", font = ("gadugi", 12, "bold"), command = DBs).grid(row = 4, column = 0, columnspan = 2, pady = 10)
Button(frame2, text = "Load", bg = "light salmon", fg = "white", font = ("gadugi", 12, "bold"), command = load_data).grid(row = 4, column = 1, columnspan = 2, pady = 10)
Button(frame2, text = "Return to Home", bg = "light salmon", fg = "maroon", font = ("gadugi", 12, "bold"), command = home).grid(row = 4, column = 2, columnspan = 2, pady = 10)
Button(frame2, text = "Next", bg = "light salmon", fg = "white", font = ("gadugi", 12, "bold"), command = CLOSE).grid(row = 5, column = 1, columnspan = 2, pady = 10)

frame1.place(x=180, y=100)
frame2.place(x = 150, y = 150)
load_data()
a.mainloop()
