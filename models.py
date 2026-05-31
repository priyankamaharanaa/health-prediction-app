from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Patient(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    full_name = db.Column(
        db.String(100),
        nullable=False
    )

    dob = db.Column(
        db.String(30),
        nullable=False
    )

    email = db.Column(
        db.String(100),
        nullable=False
    )

    glucose = db.Column(db.Float)

    haemoglobin = db.Column(db.Float)

    cholesterol = db.Column(db.Float)

    remarks = db.Column(
        db.String(255)
    )