from tkinter import *
import tkinter as tk
from datetime import datetime
import subprocess
import os
from subprocess import Popen
from time import strftime
import sqlite3
from tkinter import ttk


def refreshn():
    e1.delete(0, tk.END)
    e2.delete(0, tk.END)
    e3.delete(0, tk.END)
    e4.delete(0, tk.END)
    e5.delete(0, tk.END)
    e6.delete(0, tk.END)
    e7.delete(0, tk.END)
    e8.delete(0, tk.END)

def discount():
    ID = int(e1.get())
    Company_name = e2.get()
    Cat = e3.get()
    Price = float(e4.get())
    dis = float(e5.get())

    if Cat== "sweets":
        tax = 0.02
        disprice = round((Price - (Price* dis)+tax), 2)
    else:
        tax = 0.0
        disprice = round((Price - (Price* dis)+ tax), 2)
    Product_name = e6.get()
    date = e7.get()
    email = e8.get()

    print("ID: %s\nCompany_name: %s\nCat: %s\nPrice: %s\nDisprice: %s\nProductName: %s\nDate: %s\nEmail: %s\n" %
          (ID, Company_name, Cat, Price, disprice, Product_name, date, email))
    
    with open("Product.txt", "a") as f:
        f.write(str(ID)+ " " + Company_name + " " + Cat + " " + str(Price) + " " + str(disprice) + " " + Product_name + " " + date + " " + email+ "\n" )
    message = tk.StringVar()
    message.set("Stored successfully")

def tax_price():
    ID = int(e1.get())
    Company_name = e2.get()
    Cat = e3.get()
    Price = float(e4.get())
    dis = float(e5.get())
    if Cat== "sweets":
        tax = 0.02
        disprice = round((Price - (Price* dis)+tax), 2)
    else:
        tax = 0.0
        disprice = round((Price - (Price* dis)+ tax), 2)
    Product_name = e6.get()
    date = e7.get()
    email = e8.get()

    if Cat == "fruits":
        t = 0.04* Price
    elif Cat == "gaming":
        t = 0.10* Price
    elif Cat == "veg":
        t = 0.06* Price
    elif Cat == "clothes":
        t = 0.07* Price
    elif Cat == "sweets":
        t = 0.04* Price
    elif Cat == "Electronics":
        t = 0.10* Price
    else:
        t = 0
    newamt = (disprice + t)

    con = sqlite3.connect('Emp.db') 
    with con:
        cur = con.cursor() 
        cur.execute('CREATE TABLE IF NOT EXISTS Emp (ID TEXT, Company_name TEXT, Cat TEXT, Price TEXT, disprice TEXT, Product_name TEXT, date TEXT, email TEXT, newamt TEXT)')
        cur.execute('INSERT INTO Emp (ID, Company_name, Cat, Price, disprice, Product_name, date, email, newamt) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)',(ID, Company_name, Cat, Price, disprice, Product_name, date, email, newamt) )
        con.commit() 

    print("ID: %s\nCompany_name: %s\nCat: %s\nPrice: %s\nDisprice: %s\nProductName: %s\nDate: %s\nEmail: %s\n NewAmount: %s\n" %
          (ID, Company_name, Cat, Price, disprice, Product_name, date, email, newamt))
    
    with open("Product_tax.txt", "a") as f:
        f.write(str(ID)+ " " + Company_name + " " + Cat + " " + str(Price) + " " + str(disprice) + " " + Product_name + " " + date + " " + email + "Tax_price = " + str(newamt) + "\n" )
    message = tk.StringVar()
    message.set("Stored successfully")

def calculate_highest_lowest_from_file():
    prices = []

    try:
        with open("Product.txt", 'r') as z:
            for line in z:
                parts = line.split()
                if len(parts) >= 4:
                    try:
                        price = float(parts[3])
                        prices.append(price)
                    except ValueError:
                        pass
                else:
                    print(f"Skipping invalid line: {line.strip()}")
        if prices:
            highest_price = max(prices)
            lowest_price = min(prices)
            highest_label.config(text = "Highest Price: " + str(highest_price))
            lowest_label.config(text = "Lowest Price: " + str(lowest_price))
        else:
            highest_label.config(text = "Highest Price: N/A")
            lowest_label.config(text = "Lowest Price: N/A")

    except FileNotFoundError:
            highest_label.config(text = "Highest Price: N/A")
            lowest_label.config(text = "Lowest Price: N/A")

def addtotable():
    for item in tree.get_children():
        tree.delete(item)
    con = sqlite3.connect('Emp.db') #con is connection (connection between python and sql)
    with con:
        cur = con.cursor()
        cur.execute('SELECT * FROM Emp' )
        rows = cur.fetchall()
        for row in rows:
            tree.insert("", tk.END, values = row)

def nextPage():
    root.destroy()
    subprocess.call(["python", "product_user_login_treeview.py"])

def update_time():
    current_time = datetime.now().strftime ("%Y-%m-%d %H:%M:%S")
    #time_label.config(text = "Time: " + current_time)
    root.after(1000, update_time)

def quit_page():
    root.destroy()
    subprocess.call(["python", 'page2.py'])

def go_next():
    root.destroy()
    subprocess.call(["python", 'feed.py'])

root = tk.Tk()
#Size of the window
root.geometry('900x800')
root.config(bg = 'PeachPuff4')

#calling Label classes
#w = tk.Label(root, text = "Blue", bg = "blue", fg = "red")
#w.pack(fill = tk.X)

#w = tk.Label(root, text = "Green Plant", bg = "green", fg = "black")
#w.pack(fill = tk.X)

frame1 = Frame(root, bg = "PeachPuff4")
Label(frame1, text = "Add Items", bg = "PeachPuff4", fg = "lemon chiffon", font = ("gadugi", 16, "bold")).grid(row = 0, column = 1, pady = 20)
frame1.pack()

frame2 = Frame(root, bg = 'PeachPuff4')
Label(frame2, text = "ID                ", bg = 'PeachPuff4', fg = 'navajo white', font = ("gadugi", 10, "bold")).grid(row = 0, sticky = W)
Label(frame2, text = "Company name      ", bg = 'PeachPuff4', fg = 'navajo white', font = ("gadugi", 10, "bold")).grid(row = 2, sticky = W)
Label(frame2, text = "Category          ", bg = 'PeachPuff4', fg = 'navajo white', font = ("gadugi", 10, "bold")).grid(row = 4, sticky = W)
Label(frame2, text = "Price             ", bg = 'PeachPuff4', fg = 'navajo white', font = ("gadugi", 10, "bold")).grid(row = 6, sticky = W)
Label(frame2, text = "Discounts         ", bg = 'PeachPuff4', fg = 'navajo white', font = ("gadugi", 10, "bold")).grid(row = 8, sticky = W)
Label(frame2, text = "Product Name      ", bg = 'PeachPuff4', fg = 'navajo white', font = ("gadugi", 10, "bold")).grid(row = 10, sticky = W)
Label(frame2, text = "Date              ", bg = 'PeachPuff4', fg = 'navajo white', font = ("gadugi", 10, "bold")).grid(row = 12, sticky = W)
Label(frame2, text = "Email             ", bg = 'PeachPuff4', fg = 'navajo white', font = ("gadugi", 10, "bold")).grid(row = 14, sticky = W)

frame2.pack()

tree = ttk.Treeview(root,columns=("ID", "Company", "Category", "Price", "DisPrice", "Product", "Date", "Email", "Tax Price"), show = "headings")
tree.column("ID", width = 50, anchor = "center")
tree.column("Company", width = 120, anchor = "center")
tree.column("Category", width = 80, anchor = "center")
tree.column("Price", width = 80, anchor = "center")
tree.column("DisPrice", width = 80, anchor = "center")
tree.column("Product", width = 80, anchor = "center")
tree.column("Date", width = 80, anchor = "center")
tree.column("Email", width = 80, anchor = "center")
tree.column("Tax Price", width = 80, anchor = "center")

tree.heading("ID", text = "ID")
tree.heading("Company", text ="Company")
tree.heading("Category", text ="Category")
tree.heading("Price", text ="Price")
tree.heading("DisPrice", text ="DisPrice")
tree.heading("Product", text ="Product")
tree.heading("Date", text ="Date")
tree.heading("Email", text ="Email")
tree.heading("Tax Price", text ="Tax Price")

tree.place(x = 40, y = 500, width = 800, height = 150)

#creating text boxes
e1 = Entry(frame2, bg = "light yellow")
e1.grid(row = 0, column = 1, sticky = E)

e2 = Entry(frame2, bg = "light yellow")
e2.grid(row = 2, column = 1, sticky = E)

e3 = Entry(frame2, bg = "light yellow")
e3.grid(row = 4, column = 1, sticky = E)

e4 = Entry(frame2, bg = "light yellow")
e4.grid(row = 6, column = 1, sticky = E)

e5 = Entry(frame2, bg = "light yellow")
e5.grid(row = 8, column = 1, sticky = E)

e6 = Entry(frame2, bg = "light yellow")
e6.grid(row = 10, column = 1, sticky = E)

e7 = Entry(frame2, bg = "light yellow")
e7.grid(row = 12, column = 1, sticky = E)

e8 = Entry(frame2, bg = "light yellow")
e8.grid(row = 14, column = 1, sticky = E)

Label(frame2, text = "", bg = 'PeachPuff4', fg = 'navajo white', font = ("gadugi", 10, "bold")).grid(row = 16, sticky = W)

Button(frame2, text = "ShowTax", bg = "PeachPuff3", fg = "Black", command = tax_price).grid(row = 17, column = 2, sticky = E, pady = 5)
Button(frame2, text = "Show", bg = "PeachPuff3", fg = "Black", command = discount).grid(row = 17, column = 1, sticky = W, pady = 5)
Button(frame2, text = "Refresh", bg = "PeachPuff3", fg = "Black", command = refreshn).grid(row = 20, column = 0, sticky = W)
Button(frame2, text = "Quit", bg = "maroon", fg = "white", command = quit_page).grid(row = 17, column = 0, sticky = W, pady = 5)
Button(frame2, text = "Add to table", bg = "PeachPuff3", fg = "Black", command = addtotable).grid(row = 17, column = 4, sticky = W, pady = 5)

highest_label = Label(frame2, text = "Highest Price: ", fg = "lemon chiffon", bg = "PeachPuff4", font = ("gadugi", 8, "bold"))
highest_label.grid(row = 22, column = 1, sticky = W)

lowest_label = Label(frame2, text = "Lowest Price: ", fg = "lemon chiffon", bg = "PeachPuff4", font = ("gadugi", 8, "bold"))
lowest_label.grid(row = 24, column = 1, sticky = W)

Label(frame2, text = "", bg = 'PeachPuff4', fg = 'navajo white', font = ("gadugi", 10, "bold")).grid(row = 26, sticky = W)
Button(frame2, text = "Next", bg = "seashell4", fg = "Black", command = go_next).grid(row = 30, column = 1, sticky = W)


frame2.pack()

calculate_highest_lowest_from_file()

tk.mainloop()
