# Health Prediction Application

## Overview

A Flask-based Health Prediction Application that allows users to manage patient records and predict health risk using a Machine Learning model.

## Features

* Add Patient
* View Patients
* Update Patient Information
* Delete Patient Records
* Email Validation
* Date of Birth Validation
* AI/ML Health Risk Prediction
* SQLite Database Storage

## Technologies Used

* Python
* Flask
* SQLAlchemy
* SQLite
* Scikit-Learn
* Random Forest Classifier
* Bootstrap 5

## Project Structure

health_prediction_app/

├── app.py

├── models.py

├── predictor.py

├── validators.py

├── requirements.txt

├── README.md

├── ml/

│   ├── train_model.py

│   └── health_model.pkl

├── templates/

│   ├── index.html

│   ├── add.html

│   └── edit.html

└── static/

```
└── style.css
```

## Installation

1. Create virtual environment

python -m venv venv

2. Activate virtual environment

Windows:

venv\Scripts\activate

3. Install dependencies

pip install -r requirements.txt

4. Run the application

python app.py

5. Open browser

http://127.0.0.1:5000

## Machine Learning Model

The application uses a Random Forest Classifier to predict health risk based on:

* Glucose
* Haemoglobin
* Cholesterol

## Author

Priyanka Maharana
