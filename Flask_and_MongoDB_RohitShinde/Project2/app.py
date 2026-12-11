from flask import Flask, request, render_template, redirect, url_for
import pymongo
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

client = pymongo.MongoClient(os.getenv("MONGO_URL"))

db = client["mydatabase"]
users = db["mycollection"]
todos = db["todos"]


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/todo')
def todo():
    return render_template('todo.html')


@app.route('/submittodoitem', methods=['POST'])
def submit_todo_item():

    item_name = request.form.get('itemName', '').strip()
    item_description = request.form.get('itemDescription', '').strip()

    if not item_name or not item_description:
        return {"error": "All fields are required"}, 400

    todo_data = {"itemName": item_name,"itemDescription": item_description}

    try:
        todos.insert_one(todo_data)

        return {
            "message": "Todo item added successfully"
        }, 201

    except pymongo.errors.PyMongoError:
        app.logger.exception("Failed to insert todo item")
        return {
            "error": "Failed to add todo item"
        }, 500

@app.route('/submit', methods=['POST'])
def submit():

    username = request.form.get('username')
    password = request.form.get('password')

    try:
        

        user_data = {
            "username": username,
            "password": password
        }

        users.insert_one(user_data)

        # Redirect only when data is successfully inserted
        return redirect(url_for('success'))

    except Exception:
        return render_template(
            'index.html',
            error="Something went wrong while submitting your data. Please try again."
        )


@app.route('/success')
def success():
    return "Data submitted successfully!"


if __name__ == '__main__':
    app.run(debug=True)