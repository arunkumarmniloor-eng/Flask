from flask import Flask, request, render_template
from datetime import datetime
import pymongo
from dotenv import load_dotenv
import os 
load_dotenv()

mongo_uri = os.getenv('mongo_uri')

client = pymongo.MongoClient(mongo_uri )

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

    db.users.insert_one({
        "username": form_data.get("username"),
        "email": form_data.get("email"),
        "created_at": datetime.now()
    })

    return "Data stored successfully"


if __name__ == "__main__":
    app.run(debug=True)
