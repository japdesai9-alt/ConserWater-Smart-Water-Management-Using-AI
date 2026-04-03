from flask import Flask, request, jsonify
from db import get_connection
import pickle

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    temp = data['temperature']
    humidity = data['humidity']
    soil = data['soil_moisture']

    result = model.predict([[temp, humidity, soil]])[0]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO predictions (temperature, humidity, soil_moisture, water_required)
        VALUES (%s, %s, %s, %s)
    """, (temp, humidity, soil, result))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"water_required": round(result, 2)})

@app.route('/history', methods=['GET'])
def history():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM predictions ORDER BY created_at DESC")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
