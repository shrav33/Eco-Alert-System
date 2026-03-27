import joblib
from src.utils import get_suggestion

def predict_alert():
    # Load saved model
    model = joblib.load("model/eco_model.pkl")

    # User input
    temp = float(input("Enter Temperature (°C): "))
    humidity = float(input("Enter Humidity (%): "))
    aqi = float(input("Enter AQI: "))

    # Prediction
    prediction = model.predict([[temp, humidity, aqi]])
    alert = prediction[0]

    # Get suggestion
    suggestion = get_suggestion(alert)

    # Output
    print("\nPredicted Eco Alert Level:", alert)

    if alert == "Low":
        print("🌿")
    elif alert == "Medium":
        print("🌤️")
    else:
        print("⚠️")

    print("\nSuggestion:")
    print(suggestion)