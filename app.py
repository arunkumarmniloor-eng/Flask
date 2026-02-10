from flask import Flask, request, render_template, jsonify
from datetime import datetime
import pymongo
from dotenv import load_dotenv
import os
import json

load_dotenv()

mongo_uri = os.getenv('mongo_uri')
client = pymongo.MongoClient(mongo_uri)

db = client.test
collection = db['flask-tut']

app = Flask(__name__)

@app.route('/')
def home():
    day_of_week = datetime.today().strftime('%A')
    current_time = datetime.now().strftime('%H:%M:%S')

    return render_template(
        'index.html',
        day_of_week=day_of_week,
        current_time=current_time
    )

@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.form)

    print("Received:", form_data)

    # Store data in MongoDB
    collection.insert_one({
        "username": form_data.get("username"),
        "email": form_data.get("email"),
        "created_at": datetime.now()
    })

    return "Data stored successfully"

@app.route("/api")
def api():
    # Check if file exists
    if not os.path.exists("data.json"):
        return jsonify({"error": "data.json not found"}), 404

    try:
        with open("data.json", "r") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        return jsonify({"error": "Invalid JSON format"}), 500

    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
