import joblib

model = joblib.load("ml/health_model.pkl")

def predict_health(glucose, haemoglobin, cholesterol):

    input_data = [[
        glucose,
        haemoglobin,
        cholesterol
    ]]

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        return "Possible Diabetes Risk"

    return "Low Diabetes Risk"