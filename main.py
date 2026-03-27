from src.train import train_model, test_model
from src.predict import predict_alert

# Step 1: Train model
model = train_model()

# Step 2: Test model
test_model(model)

# Step 3: Predict using user input
predict_alert()