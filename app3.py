
#employee details
from tkinter import *
import tkinter as tk
import pandas as pd
from pandastable import Table
import os

#define function of button- to display the product details
def employee(fname, lname, email, age):
    return{
        "First Name":fname,
        "Last Name": lname,
        "Email": email,
        "Age": age,
    }

employees = []

def addemployee():
    try:
        #taking inputs
        fname = str(e1.get())
        lname = str(e2.get())
        email = str(e3.get())
        age = int(e4.get())

        emp = employee(fname, lname, email, age)
        employees.append(emp)

        e1.delete(0, tk.END)
        e2.delete(0, tk.END)
        e3.delete(0, tk.END)
        e4.delete(0, tk.END)
        
    except ValueError:
        print("Invalid input.")
    display_employee.delete('1.0', tk.END)
    display_employee.insert(tk.END,"First Name\t\t|  Last Name \t|  Email \t| Age ")
    display_employee.insert(tk.END, "-"*55 + "\n")
    for e in employees:
        display_employee.insert(
            tk.END,
            f"{e['First Name']} \t {e['Last Name']} \t| {e['Email']} \t| {e['Age']:.2f}"
        )

#save to csv file function

def save_to_csv():
    if not employees:
        display_employee.insert(tk.END, "No Details to save\n")
        return
    df = pd.DataFrame(employees)
    df.to_csv("employees.csv", index = False) #index = False means we are NOT using the inbuilt index in the csv file
    display_employee.insert(tk.END, "Details saved to 'employees.csv' \n")

#show the table
def show_csv_table():
    try:
        if not os.path.exists("employees.csv"):
            display_employee.insert(tk.END, "No CSV file found. Save products first.\n")
            return
        s = tk.Toplevel(root)
        s.title('Employee List')
        frame = tk.Frame(s)
        frame.pack(fill = 'both', expand = True)
        df = pd.read_csv('employees.csv')
        pt = Table(frame, dataframe = df)
        pt.show()
    except Exception as e:
        print("Error loading table:", e)
        display_employee.insert(tk.END, "Error loading product table!\n")

root = tk.Tk()
#Size of the window
root.geometry('400x600')
root.config(bg = 'black')
#calling Label classes
w = tk.Label(root, text = "Greenland", bg = "red", fg = "cyan")
w.pack(fill = tk.X)

w = tk.Label(root, text = "Dark Olive Green", bg = "Dark Olive Green", fg = "cyan")
w.pack(fill = tk.X)

w = tk.Label(root, text = "Cadet blue", bg = "cadet blue", fg = "cyan")
w.pack(fill = tk.X)

w = tk.Label(root, text = "Welcome to GUI First Frame", bg = "black", fg = "red", font = (10))
w.pack(fill = tk.X)

#Creating a label in frame2
frame2 = Frame(root, bg = 'black')
Label(frame2, text = "FirstName        ", bg = 'black', fg = 'cyan').grid(row = 0, sticky = W)
Label(frame2, text = "LastName         ", bg = 'black', fg = 'cyan').grid(row = 2, sticky = W)
Label(frame2, text = "Email            ", bg = 'black', fg = 'cyan').grid(row = 4, sticky = W)
Label(frame2, text = "Age              ", bg = 'black', fg = 'cyan').grid(row = 6, sticky = W)

#creating text boxes
e1 = Entry(frame2)
e1.grid(row = 0, column = 1, sticky = E)

e2 = Entry(frame2)
e2.grid(row = 2, column = 1, sticky = E)

e3 = Entry(frame2)
e3.grid(row = 4, column = 1, sticky = E)

e4 = Entry(frame2)
e4.grid(row = 6, column = 1, sticky = E)


result = Label(frame2, text = "", fg = 'red', textvariable = "mytext", bg = 'black')
result.grid(row = 10, column = 1, sticky = W)
Button(frame2, text = "Add Employee", command = addemployee, bg = "black", fg = "cyan").grid(row = 12, column = 1, sticky = E)
Label(frame2, text = "", bg = 'black', fg = 'cyan').grid(row = 14, sticky = W)

Button(frame2, text = "Show Table", bg = "black", command = show_csv_table, fg = "cyan").grid(row = 16, column = 0, sticky = W)
Button(frame2, text = "Save to CSV", command = save_to_csv, bg = "black", fg = "cyan").grid(row = 16, column = 1, sticky = E)

display_employee = Text(frame2, height = 10, width = 60, bg = 'black', fg = 'white')
display_employee.grid(row = 18, column = 0, columnspan = 3, pady = 10)
frame2.pack()
tk.mainloop()