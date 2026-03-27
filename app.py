from flask import Flask, render_template, request
import joblib
from src.utils import get_suggestion

app = Flask(__name__)

# Load model once
model = joblib.load("model/eco_model.pkl")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        temp = float(request.form.get('temperature'))
        humidity = float(request.form.get('humidity'))
        aqi = float(request.form.get('aqi'))

        prediction = model.predict([[temp, humidity, aqi]])
        alert = prediction[0]

        suggestion = get_suggestion(alert)

        return render_template(
            'index.html',
            prediction=alert,
            suggestion=suggestion,
            values=[temp, humidity, aqi]   # send list for graph
        )

    except:
        return render_template('index.html', error="Invalid input!")

if __name__ == "__main__":
    app.run(debug=True)