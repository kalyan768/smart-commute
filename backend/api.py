from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd

app = Flask(__name__)
CORS(app)

gtfs_df = pd.read_csv("../data/gtfs_stop_crowd.csv")

labels = {
    0: "Low",
    1: "Medium",
    2: "High"
}

@app.route("/")
def home():
    return jsonify({"message": "Smart Commute API Running"})

@app.route("/stops")
def stops():
    return gtfs_df.to_json(orient="records")

@app.route("/predict")
def predict():
    stop_id = request.args.get("stop")

    row = gtfs_df[gtfs_df["stop_id"].astype(str) == stop_id]

    if row.empty:
        return jsonify({"crowd_level": "Unknown"})

    level = int(row.iloc[0]["crowd_level"])

    return jsonify({
        "crowd_level": labels[level]
    })

app.run(debug=True)
