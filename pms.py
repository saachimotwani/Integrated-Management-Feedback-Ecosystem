from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import subprocess
from subprocess import Popen
from db import Database

db = Database("products.db")

def getData(event):
    selected_row = tv.focus()
    data= tv.item(selected_row)
    global row
    row = data['values']

    name.set(row[1])
    price.set(row[2])
    dop.set(row[3])
    category.set(row[4])
    email.set(row[5])
    contact.set(row[6])
    txtAddress.delete(1.0, END)
    txtAddress.insert(END, row[7])

def displayAll():
    tv.delete(*tv.get_children())
    for row in db.fetch():
        tv.insert("", END, values = row)

def add_employee():
    if txtName.get() == "" or txtPrice.get() == "" or txtdop.get() == "" or comboCategory.get() == "" or txtEmail.get() == "" or txtContact.get() == "" or txtAddress.get() == "":
        messagebox.showerror("Error in Input", "Please fill in all the details")
        return
    db.insert(txtName.get(),txtPrice.get(), txtdop.get(),comboCategory.get(), txtEmail.get(),txtContact.get(),txtAddress.get())
    messagebox.showinfo("Success", "Record Inserted")
    clearAll()
    displayAll()

def delete_employee():
    db.remove(row[0])
    clearAll()
    displayAll()

def update_employee():
    if txtName.get() == "" or txtPrice.get() == "" or txtdop.get() == "" or comboCategory.get() == "" or txtEmail.get() == "" or txtContact.get() == "" or txtAddress.get() == "":
        messagebox.showerror("Error in Input", "Please fill in all the details")
        return
    db.update(row[0], txtName.get(),txtPrice.get(), txtdop.get(),comboCategory.get(), txtEmail.get(),txtContact.get(),txtAddress.get())
    messagebox.showinfo("Success", "Record Inserted")
    clearAll()
    displayAll()

def clearAll():
    name.set("")
    price.set("")
    dop.set("")
    category.set("")
    email.set("")
    contact.set("")
    address.set("")

def go_next():
    root.destroy()
    subprocess.call(['python', 'product_app.py'])
    
def go_home():
    root.destroy()
    subprocess.call(['python', 'page2.py'])

root = Tk()
root.title("Product Management System")
root.geometry("1920x1080+0+0")
root.config(bg = "#2c3e50")
root.state ("zoomed") 

name = StringVar()
price = StringVar()
dop = StringVar()
category = StringVar()
email = StringVar()
contact = StringVar()
address = StringVar()

#Entries frame
entries_frame = Frame(root, bg = "#535c68")
entries_frame.pack(side = TOP, fill = X)
title = Label(entries_frame, text = "Product Management System", font = ("Calibri", 18, "bold"), bg = "#535c68", fg = "white")
title.grid(row = 0, columnspan = 2, padx = 10, pady = 20, sticky = "W")

lblName = Label(entries_frame, text = "Name", font = ("Calibri", 16), bg = "#535c68", fg = "white")
lblName.grid(row = 1, column = 0, padx = 10, pady = 10, sticky = "W")
txtName = Entry(entries_frame, textvariable = name , font = ("Calibri", 16), width = 30)
txtName.grid(row = 1, column = 1, padx = 10, pady = 10, sticky = "W")

lblPrice = Label(entries_frame, text = "Price", font = ("Calibri", 16), bg = "#535c68", fg = "white")
lblPrice.grid(row = 1, column = 2, padx = 10, pady = 10, sticky = "W")
txtPrice = Entry(entries_frame, textvariable = price , font = ("Calibri", 16), width = 30)
txtPrice.grid(row = 1, column = 3, padx = 10, pady = 10, sticky = "W")

lbldop = Label(entries_frame, text = "Date of Purchase", font = ("Calibri", 16), bg = "#535c68", fg = "white")
lbldop.grid(row = 2, column = 0, padx = 10, pady = 10, sticky = "W")
txtdop = Entry(entries_frame, textvariable = dop , font = ("Calibri", 16), width = 30)
txtdop.grid(row = 2, column = 1, padx = 10, pady = 10, sticky = "W")

lblCategory = Label(entries_frame, text = "Category", font = ("Calibri", 16), bg = "#535c68", fg = "white")
lblCategory.grid(row = 2, column = 2, padx = 10, pady = 10, sticky = "W")

lblEmail = Label(entries_frame, text = "Email", font = ("Calibri", 16), bg = "#535c68", fg = "white")
lblEmail.grid(row = 3, column = 0, padx = 10, pady = 10, sticky = "W")
txtEmail = Entry(entries_frame, textvariable = email , font = ("Calibri", 16), width = 30)
txtEmail.grid(row = 3, column = 1, padx = 10, pady = 10, sticky = "W")

lblContact = Label(entries_frame, text = "Contact No.", font = ("Calibri", 16), bg = "#535c68", fg = "white")
lblContact.grid(row = 3, column = 2, padx = 10, pady = 10, sticky = "W")
txtContact = Entry(entries_frame, textvariable = contact , font = ("Calibri", 16), width = 30)
txtContact.grid(row = 3, column = 3, padx = 10, pady = 10, sticky = "W")

comboCategory = ttk.Combobox(entries_frame, font=("Calibri", 16), width = 28, textvariable= category, state = "readonly")
comboCategory['values'] = ("Fruits","Sweets", "Electronics", "Apparel", "Health",  "Beauty")
comboCategory.grid(row = 2, column = 3, padx = 10, sticky = "W")

lblAddress = Label(entries_frame, text = "Address", font = ("Calibri", 16), bg = "#535c68", fg = "white")
lblAddress.grid(row = 4, column = 0, padx = 10, pady = 10, sticky = "W")
txtAddress = Entry(entries_frame, textvariable = address , font = ("Calibri", 16), width = 30)
txtAddress.grid(row = 4, column = 1, padx = 10, pady = 10, sticky = "W")

btn_frame = Frame(entries_frame, bg = "#535c68")
btn_frame.grid(row = 6, column = 0, columnspan = 4, padx = 10, pady = 10, sticky = "W")
btnAdd = Button(btn_frame, command = add_employee, text = "Add Details", width = 15, font =("Calibri", 16, "bold") , fg = "white",
                bg = "#16a085", bd = 0).grid(row = 0, column = 0)

btnEdit =  Button(btn_frame, command = update_employee, text = "Update Details", width = 15, font =("Calibri", 16, "bold") , fg = "white",
                bg = "#2980b9", bd = 0).grid(row = 0, column = 1, padx = 10)

btnDelete =  Button(btn_frame, command = delete_employee, text = "Delete Details", width = 15, font =("Calibri", 16, "bold") , fg = "white",
                bg = "#c0392b", bd = 0).grid(row = 0, column = 2, padx = 10)

btnClear =  Button(btn_frame, command = clearAll, text = "Clear Details", width = 15, font =("Calibri", 16, "bold") , fg = "white",
                bg = "#f39c12", bd = 0).grid(row = 0, column = 3, padx = 10)

btnAdd = Button(btn_frame, command = go_next, text = "Next", width = 5, font =("Calibri", 16, "bold") , fg = "white",
                bg = "#44c61c", bd = 0).grid(row = 0, column = 7, padx = 10)

btnAdd = Button(btn_frame, command = go_home, text = "Return to Home", width = 15, font =("Calibri", 16, "bold") , fg = "white",
                bg = "#af29b9", bd = 0).grid(row = 0, column = 8, padx = 10)

#Table Frame
tree_frame = Frame(root, bg = "#ecf0f1")
tree_frame.place(x = 0, y = 480, width = 1980, height = 520)
style = ttk.Style()
style.configure("mystyle.Treeview", font = ('Calibri', 18),
                rowheight = 50)
style.configure("mystyle.Treeview. Heading", font = ('Calibri', 18))
tv = ttk.Treeview(tree_frame, columns = (1,2,3,4,5,6,7,8), style = "mystyle.Treeview")

tv.heading("1", text = "ID")
tv.column("1", width = 100,  stretch = False)

tv.heading("2", text = "Name")
tv.column("2", width = 200, stretch = False)

tv.heading("3", text = "Price")
tv.column("3", width = 100, stretch = False)

tv.heading("4", text = "D-O-P")
tv.column("4", width = 150, stretch = False)

tv.heading("5", text = "Category")
tv.column("5", width = 150, stretch = False)

tv.heading("6", text = "Email")
tv.column("6", width = 200, stretch = False)

tv.heading("7", text = "Contact")
tv.column("7", width = 200, stretch = False)

tv.heading("8", text = "Address")
tv.column("8", width = 200, stretch = False)


tv['show'] = 'headings'
tv.bind("<ButtonRelease-1>", getData)
tv.pack(fill = X)


displayAll()

root.mainloop()
