from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os
import uuid

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if not os.path.exists('database.db'):
        conn = get_db_connection()
        with open('database/schema.sql', 'r') as f:
            conn.executescript(f.read())
        conn.close()

@app.route('/')
def dashboard():
    return redirect(url_for('items'))

@app.route('/items')
def items():
    conn = get_db_connection()
    try:
        items = conn.execute('SELECT * FROM items').fetchall()
        # Convert to list of dictionaries for easier template handling
        items_list = [dict(item) for item in items]
    except:
        items_list = []
    conn.close()
    return render_template('index.html', items=items_list)

@app.route('/add_item', methods=['POST'])
def add_item():
    # generate a unique ID
    item_id = str(uuid.uuid4()) 
    
    # Get data from form
    name = request.form.get('name')
    grade = request.form.get('grade')
    opening_stock = request.form.get('opening_stock', 0)
    rate = request.form.get('rate', 0)
    
    conn = get_db_connection()
    conn.execute('INSERT INTO items (id, name, grade, stock_quantity, current_rate) VALUES (?, ?, ?, ?, ?)', 
                 (item_id, name, grade, opening_stock, rate))
    conn.commit()
    conn.close()
    return redirect(url_for('items'))

@app.route('/edit_item/<item_id>')
def edit_item(item_id):
    conn = get_db_connection()
    item = conn.execute('SELECT * FROM items WHERE id = ?', (item_id,)).fetchone()
    conn.close()
    if item:
        return render_template('edit_item.html', item=dict(item))
    else:
        return redirect('/items')

@app.route('/update_item/<item_id>', methods=['POST'])
def update_item(item_id):
    name = request.form.get('name')
    grade = request.form.get('grade')
    opening_stock = request.form.get('opening_stock', 0)
    rate = request.form.get('rate', 0)
    
    conn = get_db_connection()
    conn.execute('UPDATE items SET name = ?, grade = ?, stock_quantity = ?, current_rate = ? WHERE id = ?', 
                 (name, grade, opening_stock, rate, item_id))
    conn.commit()
    conn.close()
    return redirect(url_for('items'))

@app.route('/manage_items')
def manage_items():
    conn = get_db_connection()
    try:
        items = conn.execute('SELECT * FROM items').fetchall()
        # Convert to list of dictionaries for easier template handling
        items_list = [dict(item) for item in items]
    except:
        items_list = []
    conn.close()
    return render_template('manage_items.html', items=items_list)

@app.route('/delete_item/<item_id>')
def delete_item(item_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM items WHERE id = ?', (item_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('items'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)