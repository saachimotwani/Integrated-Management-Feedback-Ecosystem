import customtkinter as ctk
from tkinter import ttk, messagebox
from database import Database
from models import Customer, ElectronicProduct, Order

ctk.set_appearance_mode("dark")

class OrderApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.selected_order_id = None
        
        self.title("Order Management System")
        self.geometry("1100x600")

        self.create_ui()
        self.load_orders()

    def create_ui(self):
        frame = ctk.CTkFrame(self)
        frame.pack(fill = "x", padx = 10, pady = 10)

        self.customer_name = ctk.CTkEntry(frame, placeholder_text = "Customer Name")
        self.customer_name.grid(row = 0, column = 0, padx = 5, pady = 5)

        self.email = ctk.CTkEntry(frame, placeholder_text = "Email")
        self.email.grid(row = 0, column = 1, padx = 5, pady = 5)
    
        self.product_name = ctk.CTkEntry(frame, placeholder_text = "Product Name")
        self.product_name.grid(row = 1, column =0, padx = 5, pady = 5)

        self.price = ctk.CTkEntry(frame, placeholder_text = "Price")
        self.price.grid(row = 1, column =1, padx = 5, pady = 5)

        self.warranty = ctk.CTkEntry(frame, placeholder_text = "Warranty")
        self.warranty.grid(row = 1, column =2, padx = 5, pady = 5)

        ctk.CTkButton(frame, text = "Add Order", command = self.add_order).grid(row = 2, column = 0, pady = 10)
        ctk.CTkButton(frame, text = "Update Order", command = self.update_order).grid(row = 2, column = 1, pady = 10)
        ctk.CTkButton(frame, text = "Delete Order", command = self.delete_order).grid(row = 2, column = 2, pady = 10)
        ctk.CTkButton(frame, text = "Clear", command = self.clear_fields).grid(row = 2, column = 3, pady = 10)
        

        self.search_entry = ctk.CTkEntry(self, placeholder_text  = "Search by Customer Name")
        self.search_entry.pack(padx = 10, pady = 5)

        ctk.CTkButton(self, text = "Search", command = self.search_orders).pack(pady = 5)

        self.tree = ttk.Treeview(
            self,
            columns = ("ID", "Customer", "Email", "Product","Price", "Discount"),
            show = "headings"
        )
        self.tree.pack(fill = "both", expand = True, padx = 10, pady = 10)

        for col in self.tree["columns"]:
            self.tree.heading(col, text = col)
            self.tree.column(col, anchor = "center")
        
        self.tree.bind("<<TreeviewSelect>>", self.get_selected_row)
    
    def add_order(self):
        try:
            customer = Customer(self.customer_name.get(), self.email.get())
            cust_id = customer.save(self.db)

            product = ElectronicProduct(
                self.product_name.get(),
                float(self.price.get()),
                self.warranty.get()
            )
            prod_id = product.save(self.db)

            order = Order(cust_id, prod_id, product.discount_price)
            order.save(self.db)

            self.load_orders()
            self.clear_fields()
            messagebox.showinfo("Success", "Order Added")

        except ValueError:
            messagebox.showerror("Error", "Invalid price")
    
    def load_orders(self):
        self.tree.delete(*self.tree.get_children())
        self.db.cursor.execute("""
        SELECT o.id, c.name, c.email, p.name, p.price, o.discounted_price
        FROM orders o
        JOIN customers c ON o.customer_id = c.id
        JOIN products p ON o.product_id = p.id                                               
         """)
        
        for row in self.db.cursor.fetchall():
            self.tree.insert("", "end", values = row)
    
    def get_selected_row(self, event):
        selected = self.tree.focus()
        values = self.tree.item(selected, "values")

        if values:
            self.selected_order_id = values[0]

            self.customer_name.delete(0, "end")
            self.customer_name.insert(0, values[1])

            self.email.delete(0, "end")
            self.email.insert(0, values[2])

            self.product_name.delete(0, "end")
            self.product_name.insert(0, values[3])

            self.price.delete(0, "end")
            self.price.insert(0, values[4])

    def update_order(self):
        if not self.selected_order_id:
            messagebox.showerror("Error", "Select an order first")
            return
        
        try:
            self.db.cursor.execute ("""
            UPDATE products
            SET name =?, price =?, warranty =?
            WHERE id = (SELECT product_id FROM orders WHERE id =?)        
                                    
            """, (
                self.product_name.get(),
                float(self.price.get()),
                self.warranty.get(),
                self.selected_order_id
            ))

            self.db.conn.commit()
            self.load_orders()
            messagebox.showinfo("Success", "Order Updated")
        
        except ValueError:
            messagebox.showerror("Error", "Invalid price")

    def delete_order(self):
      if not self.selected_order_id:
            messagebox.showerror("Error", "Select an order first")
            return
      if messagebox.askyesno("Confirm", "Delete this order?"):
          self.db.cursor.execute("DELETE FROM orders WHERE id=?", (self.selected_order_id,))
          self.db.conn.commit()
          self.load_orders()
          self.clear_fields()
    
    def clear_fields(self):
        self.customer_name.delete(0,"end")
        self.email.delete(0,"end")
        self.product_name.delete(0,"end")
        self.price.delete(0,"end")
        self.warranty.delete(0,"end")
        self.selected_order_id = None

    def search_orders(self):
        keyword = self.search_entry.get()

        self.tree.delete(*self.tree.get_children())
        self.db.cursor.execute("""
        SELECT o.id, c.name, c.email, p.name, p.price, o.discounted_price
        FROM orders o
        JOIN customers c ON o.customer_id = c.id
        JOIN products p ON o.product_id = p.id
        WHERE c.name LIKE ?        
        """, ('%' + keyword + '%',))

        for row in self.db.cursor.fetchall():
            self.tree.insert("", "end", values = row)

if __name__ == "__main__":
    app = OrderApp()
    app.mainloop()
