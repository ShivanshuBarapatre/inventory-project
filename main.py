from fastapi import FastAPI, HTTPException
import sqlite3
from pydantic import BaseModel
from lib import calculate_price    # adjust if the function name differs

app = FastAPI()

DB = "database.db"

def get_conn():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

class Order(BaseModel):
    product_id: int
    quantity: int

@app.get("/api/products")
def get_products():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products")
    rows = cur.fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.post("/api/order")
def create_order(order: Order):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("SELECT * FROM products WHERE id=?", (order.product_id,))
    product = cur.fetchone()

    if not product:
        raise HTTPException(404, "Product not found")

    if order.quantity > product["stock"]:
        raise HTTPException(400, "Not enough stock")

    # Convert row to dict for lib.py
    prod_data = dict(product)

    # Call legacy price calculator
    total = calculate_price(prod_data, order.quantity)

    # Update stock
    new_stock = product["stock"] - order.quantity
    cur.execute("UPDATE products SET stock=? WHERE id=?", (new_stock, order.product_id))
    conn.commit()
    conn.close()

    return {"product_id": order.product_id, "quantity": order.quantity, "total": total}
