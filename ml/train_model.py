import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier

data = {
    "Glucose":[80,90,100,120,150,180],
    "Haemoglobin":[15,14,13,12,11,10],
    "Cholesterol":[150,170,180,220,260,300],
    "Outcome":[0,0,0,1,1,1]
}

df = pd.DataFrame(data)

X = df[["Glucose","Haemoglobin","Cholesterol"]]
y = df["Outcome"]

model = RandomForestClassifier()

model.fit(X,y)

joblib.dump(model,"health_model.pkl")

print("Model trained successfully")