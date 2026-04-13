from models import db
from datetime import datetime

class Application(db.Model):
    id             = db.Column(db.Integer, primary_key=True)
    full_name      = db.Column(db.String(120))
    id_number      = db.Column(db.String(50))
    kcse_results   = db.Column(db.String(10))
    kcpe_results   = db.Column(db.String(10))
    course_applied = db.Column(db.String(150))
    level          = db.Column(db.String(30))   # Degree / Diploma / Certificate
    status         = db.Column(db.String(20), default='pending')
    date_submitted = db.Column(db.DateTime, default=datetime.now)

    # Link to which student submitted this application
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'))
