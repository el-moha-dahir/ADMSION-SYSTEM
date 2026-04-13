from models import db

class Student(db.Model):
    id         = db.Column(db.Integer, primary_key=True)
    full_name  = db.Column(db.String(120))
    id_number  = db.Column(db.String(50), unique=True)
    email      = db.Column(db.String(120))
    phone      = db.Column(db.String(20))
    password   = db.Column(db.String(100))

    # One student can submit one or more applications
    applications = db.relationship('Application', backref='student', lazy=True)
