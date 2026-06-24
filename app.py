from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///patients.db'

db=SQLAlchemy(app)

class Patient(db.Model):

    id=db.Column(db.Integer,primary_key=True)

    name=db.Column(db.String(100))

    email=db.Column(db.String(100))

    glucose=db.Column(db.String(50))


with app.app_context():
    db.create_all()


@app.route('/')
def home():

    patients=Patient.query.all()

    return render_template(
        'index.html',
        patients=patients
    )


@app.route('/add',methods=['POST'])
def add():

    patient=Patient(

        name=request.form['name'],
        email=request.form['email'],
        glucose=request.form['glucose']

    )

    db.session.add(patient)

    db.session.commit()

    return redirect('/')


@app.route('/delete/<int:id>')
def delete(id):

    patient=Patient.query.get(id)

    db.session.delete(patient)

    db.session.commit()

    return redirect('/')


@app.route('/edit/<int:id>',methods=['GET','POST'])
def edit(id):

    patient=Patient.query.get(id)

    if request.method=="POST":

        patient.name=request.form['name']

        patient.email=request.form['email']

        patient.glucose=request.form['glucose']

        db.session.commit()

        return redirect('/')

    return render_template(
        'edit.html',
        patient=patient
    )


if __name__=="__main__":
    app.run(debug=True)