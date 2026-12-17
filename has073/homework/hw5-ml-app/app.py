import joblib
import numpy as np
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)
model = joblib.load("model.joblib")

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Student Performance Prediction</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; padding: 0 16px; background: #f8fafc; }
    form { background: #fff; padding: 20px; border-radius: 8px; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }
    label { display: block; margin-top: 12px; font-weight: bold; }
    input { width: 100%; padding: 10px; margin-top: 6px; border: 1px solid #cbd5e1; border-radius: 6px; box-sizing: border-box; }
    button { margin-top: 16px; padding: 10px 16px; background: #2563eb; color: #fff; border: none; border-radius: 6px; cursor: pointer; font-weight: bold; }
    .result { margin-top: 20px; padding: 16px; background: #eff6ff; border-radius: 8px; font-size: 18px; font-weight: bold; }
  </style>
</head>
<body>
  <h1>Student Performance Prediction</h1>
  <form method="POST">
    <label>Study Hours per Day</label>
    <input type="number" step="0.1" name="study_hours" value="{{ study_hours or '' }}" required>
    <label>Attendance (%)</label>
    <input type="number" step="0.1" name="attendance" value="{{ attendance or '' }}" required>
    <label>Sleep Hours per Day</label>
    <input type="number" step="0.1" name="sleep_hours" value="{{ sleep_hours or '' }}" required>
    <button type="submit">Predict Score</button>
  </form>
  {% if score is not none %}
  <div class="result">Predicted Score: {{ score }}</div>
  {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    score = None
    study_hours = ""
    attendance = ""
    sleep_hours = ""
    if request.method == "POST":
        study_hours = request.form.get("study_hours", "")
        attendance = request.form.get("attendance", "")
        sleep_hours = request.form.get("sleep_hours", "")
        features = np.array([[float(study_hours), float(attendance), float(sleep_hours)]])
        pred = float(model.predict(features)[0])
        score = round(max(0.0, min(100.0, pred)), 2)
    return render_template_string(
        HTML_PAGE,
        score=score,
        study_hours=study_hours,
        attendance=attendance,
        sleep_hours=sleep_hours,
    )

@app.route("/predict", methods=["POST"])
def predict_api():
    data = request.get_json(force=True)
    features = np.array([[
        float(data["study_hours"]),
        float(data["attendance"]),
        float(data["sleep_hours"]),
    ]])
    pred = float(model.predict(features)[0])
    score = round(max(0.0, min(100.0, pred)), 2)
    return jsonify({"predicted_score": score})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
