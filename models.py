class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email
    
class Customer(Person):
    def __init__(self, name, email):
        super().__init__(name, email)
    def save(self, db):
        db.cursor.execute(
            "INSERT INTO customers (name, email) VALUES (?,?)",
            (self.name, self.email)
        )
        db.conn.commit()
        return db.cursor.lastrowid
    
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    
class ElectronicProduct(Product):
    def __init__(self, name, price, warranty):
        super().__init__(name, price)
        self.warranty = warranty
        self.discount_price = price - (price* 0.12)
    
    def save(self, db):
        db.cursor.execute(
            "INSERT INTO products (name, price, warranty) VALUES (?,?,?)",
            (self.name, self.price, self.warranty)
        )
        db.conn.commit()
        return db.cursor.lastrowid

class Order:
    def __init__(self, customer_id, product_id, discounted_price):
        self.customer_id = customer_id
        self.product_id = product_id
        self.discounted_price = discounted_price
    def save(self, db):
        db.cursor.execute(
            "INSERT INTO orders (customer_id, product_id, discounted_price) VALUES (?,?,?)",
            (self.customer_id, self.product_id, self.discounted_price)
        )
        db.conn.commit()
