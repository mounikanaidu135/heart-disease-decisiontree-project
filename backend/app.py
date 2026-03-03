from flask import Flask, request, jsonify
import pickle
from pymongo import MongoClient

app = Flask(__name__)

# Load model
model = pickle.load(open("../model/model.pkl","rb"))

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["heartDB"]
collection = db["predictions"]

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    age = float(data["age"])
    cholesterol = float(data["cholesterol"])
    maxhr = float(data["maxhr"])

    prediction = model.predict([[age,cholesterol,maxhr]])[0]

    result = "Heart Disease Detected" if prediction==1 else "No Heart Disease"

    # Store prediction
    collection.insert_one({
        "age":age,
        "cholesterol":cholesterol,
        "maxhr":maxhr,
        "prediction":result
    })

    return jsonify({"prediction":result})

if __name__ == "__main__":
    app.run(port=5000)