# --------------------------------------------------------------
# Developed by Group 12
# Mini E-Commerce Application - Scalable Services Assignment
# Authors: Rahul Krishnan C, Sutapa Sinha, Uzma Shakeel
# Date: 2025-11-06
# --------------------------------------------------------------
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
from typing import List

DB = '/data/product.db'

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS products
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, price REAL, stock INTEGER)''')
    # Seed sample products if empty
    c.execute('SELECT COUNT(*) FROM products')
    if c.fetchone()[0] == 0:
        c.executemany('INSERT INTO products (name, price, stock) VALUES (?,?,?)', [
            ('Widget A', 9.99, 100),
            ('Widget B', 19.99, 50),
            ('Gadget C', 29.99, 20),
        ])
    conn.commit()
    conn.close()

app = FastAPI(title='Product Service')
@app.on_event('startup')
def startup():
    init_db()

class ProductIn(BaseModel):
    name: str
    price: float
    stock: int

class ProductOut(ProductIn):
    id: int

@app.get('/products', response_model=List[ProductOut])
def list_products():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('SELECT id,name,price,stock FROM products')
    rows = c.fetchall()
    conn.close()
    return [dict(id=r[0], name=r[1], price=r[2], stock=r[3]) for r in rows]

@app.get('/products/{product_id}', response_model=ProductOut)
def get_product(product_id: int):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('SELECT id,name,price,stock FROM products WHERE id=?', (product_id,))
    r = c.fetchone()
    conn.close()
    if not r:
        raise HTTPException(status_code=404, detail='Product not found')
    return dict(id=r[0], name=r[1], price=r[2], stock=r[3])

@app.post('/products', response_model=ProductOut, status_code=201)
def create_product(p: ProductIn):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('INSERT INTO products (name,price,stock) VALUES (?,?,?)', (p.name,p.price,p.stock))
    conn.commit()
    pid = c.lastrowid
    conn.close()
    return dict(id=pid, **p.dict())

@app.post('/products/{product_id}/decrement')
def decrement_stock(product_id: int, quantity: int = 1):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('SELECT stock FROM products WHERE id=?', (product_id,))
    r = c.fetchone()
    if not r:
        conn.close()
        raise HTTPException(status_code=404, detail='Product not found')
    stock = r[0]
    if stock < quantity:
        conn.close()
        raise HTTPException(status_code=400, detail='Insufficient stock')
    c.execute('UPDATE products SET stock=? WHERE id=?', (stock-quantity, product_id))
    conn.commit()
    conn.close()
    return {'product_id': product_id, 'decremented': quantity, 'remaining_stock': stock-quantity}
