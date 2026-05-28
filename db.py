import sqlite3

class Database:
    def __init__(self, db):
        self.con = sqlite3.connect(db)
        self.cur = self.con.cursor()
        sql = """
        CREATE TABLE IF NOT EXISTS products(
            id Integer Primary Key,
            name text,
            price text,
            dop text,
            category text,
            email text,
            contact text,
            address text
        )
        """
        self.cur.execute(sql)
        self.con.commit()
    
    def insert(self, name, price, dop, category, email, contact, address):
        self.cur.execute("Insert into products values (NULL,?,?,?,?,?,?,?)",
                         (name, price, dop, category, email, contact, address ))
        self.con.commit()
    
    def fetch(self):
        self.cur.execute("SELECT * from products")
        rows = self.cur.fetchall()
        return rows
    
    def remove(self, id):
        self.cur.execute("Delete from products where id = ?", (id,))
        self.con.commit()
    
    def update(self, id, name, price, dop, category, email, contact, address):
        self.cur.execute("Update products set name =?, price =?, dop =?, category =?, email =?, contact =?, address =? where id =?",
             (name, price, dop, category, email, contact, address, id))
        self.con.commit()
