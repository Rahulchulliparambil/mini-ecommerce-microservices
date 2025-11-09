# --------------------------------------------------------------
# Developed by Group 12
# Mini E-Commerce Application - Scalable Services Assignment
# Authors: Rahul Krishnan C, Sutapa Sinha, Uzma Shakeel
# Date: 2025-11-06
# --------------------------------------------------------------
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3, requests, os
from typing import List

DB = '/data/order.db'
PRODUCT_SERVICE_URL = os.getenv('PRODUCT_SERVICE_URL', 'http://product-service:8001')

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS orders
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, product_id INTEGER, quantity INTEGER, total REAL)''')
    conn.commit()
    conn.close()

app = FastAPI(title='Order Service')
@app.on_event('startup')
def startup():
    init_db()

class OrderIn(BaseModel):
    product_id: int
    quantity: int

class OrderOut(OrderIn):
    id: int
    total: float

@app.post('/orders', response_model=OrderOut, status_code=201)
def create_order(o: OrderIn):
    # Check product exists and get price via Product Service
    try:
        r = requests.get(f'{PRODUCT_SERVICE_URL}/products/{o.product_id}', timeout=5)
    except Exception as e:
        raise HTTPException(status_code=503, detail=f'Product service unreachable: {e}')
    if r.status_code == 404:
        raise HTTPException(status_code=404, detail='Product not found')
    if r.status_code != 200:
        raise HTTPException(status_code=503, detail='Product service error')
    prod = r.json()
    price = prod['price']
    # Decrement stock
    dec = requests.post(f'{PRODUCT_SERVICE_URL}/products/{o.product_id}/decrement', params={'quantity': o.quantity}, timeout=5)
    if dec.status_code != 200:
        raise HTTPException(status_code=400, detail=f'Failed to decrement stock: {dec.text}')
    total = price * o.quantity
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('INSERT INTO orders (product_id,quantity,total) VALUES (?,?,?)', (o.product_id,o.quantity,total))
    conn.commit()
    oid = c.lastrowid
    conn.close()
    return dict(id=oid, product_id=o.product_id, quantity=o.quantity, total=total)

@app.get('/orders', response_model=List[OrderOut])
def list_orders():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('SELECT id,product_id,quantity,total FROM orders')
    rows = c.fetchall()
    conn.close()
    return [dict(id=r[0], product_id=r[1], quantity=r[2], total=r[3]) for r in rows]
