from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

# Path to the JSON file
DATA_FILE = 'transactions.json'

# Function to read data from the JSON file
def read_data():
    if not os.path.exists(DATA_FILE):
        return {'income': [], 'expenses': []}
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

# Function to write data to the JSON file
def write_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

@app.route('/')
def index():
    data = read_data()
    total_income = sum(item['amount'] for item in data['income'])
    total_expenses = sum(item['amount'] for item in data['expenses'])
    balance = total_income - total_expenses
    return render_template('index.html', total_income=total_income, total_expenses=total_expenses, balance=balance)

@app.route('/add', methods=['GET', 'POST'])
def add_transaction():
    if request.method == 'POST':
        trans_type = request.form['type']
        category = request.form['category']
        amount = float(request.form['amount'])
        data = read_data()
        data[trans_type].append({'category': category, 'amount': amount})
        write_data(data)
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/transactions')
def view_transactions():
    data = read_data()
    return render_template('transactions.html', transactions=data)

if __name__ == '__main__':
    app.run(debug=True)
