import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

def train_model():
    # Load training data
    data = pd.read_csv("data/eco_train.csv")

    # Features and target
    X = data[['Temperature', 'Humidity', 'AQI']]
    y = data['Alert']

    # Create model
    model = RandomForestClassifier()

    # Train model
    model.fit(X, y)

    # Save model
    joblib.dump(model, "model/eco_model.pkl")

    print("Model trained and saved!")

    return model


def test_model(model):
    # Load test data
    test_data = pd.read_csv("data/eco_test.csv")

    X_test = test_data[['Temperature', 'Humidity', 'AQI']]
    y_test = test_data['Alert']

    accuracy = model.score(X_test, y_test)

    print("Model Accuracy:", accuracy)