from flask import Flask
from flask import render_template
from flask import request
from flask import redirect

from models import db
from models import Patient

from predictor import predict_health
from validators import validate_email, validate_dob

app = Flask(__name__)

app.config[
    "SQLALCHEMY_DATABASE_URI"
] = "sqlite:///health.db"

db.init_app(app)

with app.app_context():
    db.create_all()


# ======================
# HOME PAGE
# ======================
@app.route("/")
def index():

    patients = Patient.query.all()

    return render_template(
        "index.html",
        patients=patients
    )


# ======================
# ADD PATIENT
# ======================
@app.route("/add", methods=["GET", "POST"])
def add():

    if request.method == "POST":


        if not validate_email(request.form["email"]):
            return "Invalid Email"

        if not validate_dob(request.form["dob"]):
            return "DOB cannot be in future"

        remarks = predict_health(
            float(request.form["glucose"]),
            float(request.form["haemoglobin"]),
            float(request.form["cholesterol"])
        )

        patient = Patient(
            full_name=request.form["name"],
            dob=request.form["dob"],
            email=request.form["email"],
            glucose=float(request.form["glucose"]),
            haemoglobin=float(request.form["haemoglobin"]),
            cholesterol=float(request.form["cholesterol"]),
            remarks=remarks
        )

        db.session.add(patient)
        db.session.commit()

        return redirect("/")

    return render_template("add.html")


# ======================
# DELETE PATIENT
# ======================
@app.route("/delete/<int:id>")
def delete(id):

    patient = Patient.query.get(id)

    db.session.delete(patient)
    db.session.commit()

    return redirect("/")




# Edit Patient 
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):

    patient = Patient.query.get_or_404(id)

    if request.method == "POST":

        if not validate_email(request.form["email"]):
            return "Invalid Email"

        if not validate_dob(request.form["dob"]):
            return "DOB cannot be in future"



        patient.full_name = request.form["name"]
        patient.dob = request.form["dob"]
        patient.email = request.form["email"]

        patient.glucose = float(request.form["glucose"])
        patient.haemoglobin = float(request.form["haemoglobin"])
        patient.cholesterol = float(request.form["cholesterol"])

        patient.remarks = predict_health(
            patient.glucose,
            patient.haemoglobin,
            patient.cholesterol
        )

        db.session.commit()

        return redirect("/")

    return render_template("edit.html", patient=patient)







# ======================
# RUN APPLICATION
# ======================
if __name__ == "__main__":
    app.run(debug=True)