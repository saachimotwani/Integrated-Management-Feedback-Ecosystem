
from tkinter import *
import tkinter as tk
import pandas as pd
from pandastable import Table
import os

#define function of button- to display the product details
def discount(id, name, category, price):

    o_p = price
    if category == "fruits":
        price -= price* 0.12
    elif category == "sweets":
        price -= price *0.10
    
    return{
        "id":id,
        "name": name,
        "category": category,
        "original price": o_p,
        "discounted_price": round(price,2)
    }

products = []

def addproduct():
    try:
        #taking inputs
        id = int(prod_id.get())
        name = str(prod_name.get())
        category = str(prod_cat.get())
        price = float(prod_price.get())

        product = discount(id, name, category, price)
        products.append(product)

        prod_id.delete(0, tk.END)
        prod_name.delete(0, tk.END)
        prod_cat.delete(0, tk.END)
        prod_price.delete(0, tk.END)
        
    except ValueError:
        print("Invalid input.")
    display_product.delete('1.0', tk.END)
    display_product.insert(tk.END,"ID\t\t|  Name \t|  Category \t| Original Price | Discounted Price")
    display_product.insert(tk.END, "-"*55 + "\n")
    for p in products:
        display_product.insert(
            tk.END,
            f"{p['id']} \t {p['name']} \t| {p['category']} \t| {p['original price']:.2f} | {p['discounted_price']:.2f}"
        )

#save to csv file function

def save_to_csv():
    if not products:
        display_product.insert(tk.END, "No products to save\n")
        return
    df = pd.DataFrame(products)
    df.to_csv("products.csv", index = False)
    display_product.insert(tk.END, "Products saved to 'products.csv \n")

#show the table
def show_csv_table():
    try:
        if not os.path.exists("products.csv"):
            display_product.insert(tk.END, "No CSV file found. Save products first.\n")
            return
        s = tk.Toplevel(root)
        s.title('Product Table')
        frame = tk.Frame(s)
        frame.pack(fill = 'both', expand = True)
        df = pd.read_csv('products.csv')
        pt = Table(frame, dataframe = df)
        pt.show()
    except Exception as e:
        print("Error loading table:", e)
        display_product.insert(tk.END, "Error loading product table!\n")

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
Label(frame2, text = "Grade            ", bg = 'black', fg = 'cyan').grid(row = 8, sticky = W)
Label(frame2, text = "Marks            ", bg = 'black', fg = 'cyan').grid(row = 10, sticky = W)

#creating text boxes
e1 = Entry(frame2)
e1.grid(row = 0, column = 1, sticky = E)

e2 = Entry(frame2)
e2.grid(row = 2, column = 1, sticky = E)

e3 = Entry(frame2)
e3.grid(row = 4, column = 1, sticky = E)

e4 = Entry(frame2)
e4.grid(row = 6, column = 1, sticky = E)

e5 = Entry(frame2)
e5.grid(row = 8, column = 1, sticky = E)

e6 = Entry(frame2)
e6.grid(row = 10, column = 1, sticky = E)

result = Label(frame2, text = "", fg = 'red', textvariable = "mytext", bg = 'black')
result.grid(row = 12, column = 1, sticky = W)
Button(frame2, text = "Login", bg = "black", fg = "cyan").grid(row = 14, column = 1, sticky = E)

frame2.pack()


#frame 3
frame3 = Frame(root, bg = 'black')
Label(frame3, text = "", bg = 'black', fg = 'cyan').grid(row = 0, sticky = W)
Label(frame3, text = "Product ID        ", bg = 'black', fg = 'cyan').grid(row = 2, sticky = W)
Label(frame3, text = "Product Name      ", bg = 'black', fg = 'cyan').grid(row = 4, sticky = W)
Label(frame3, text = "Category          ", bg = 'black', fg = 'cyan').grid(row = 6, sticky = W)
Label(frame3, text = "Price             ", bg = 'black', fg = 'cyan').grid(row = 8, sticky = W)
Label(frame3, text = "", bg = 'black', fg = 'cyan').grid(row = 10, sticky = W)


#creating text boxes
prod_id = Entry(frame3)
prod_id.grid(row = 2, column = 1, sticky = E)

prod_name = Entry(frame3)
prod_name.grid(row = 4, column = 1, sticky = E)

prod_cat = Entry(frame3)
prod_cat.grid(row = 6, column = 1, sticky = E)

prod_price = Entry(frame3)
prod_price.grid(row = 8, column = 1, sticky = E)

Button(frame3, text = "Add Product", command = addproduct, bg = "black", fg = "cyan").grid(row = 16, column = 1, sticky = E)
Label(frame3, text = "", bg = 'black', fg = 'cyan').grid(row = 18, sticky = W)

Button(frame3, text = "Show Table", bg = "black", command = show_csv_table, fg = "cyan").grid(row = 20, column = 0, sticky = W)
Button(frame3, text = "Save to CSV", command = save_to_csv, bg = "black", fg = "cyan").grid(row = 20, column = 1, sticky = E)

display_product = Text(frame3, height = 10, width = 60, bg = 'black', fg = 'white')
display_product.grid(row = 22, column = 0, columnspan = 3, pady = 10)
frame3.pack()
tk.mainloop()
