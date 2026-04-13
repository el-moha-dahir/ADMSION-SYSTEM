from flask import Blueprint, render_template, request, redirect, url_for, session
from models.student import Student
from models.application import Application
from models import db

student = Blueprint('student', __name__, url_prefix='/student')


# Student dashboard
@student.route('/dashboard')
def dashboard():
    if 'student_id' not in session:
        return redirect(url_for('auth.login'))

    me = Student.query.get(session['student_id'])
    my_applications = Application.query.filter_by(student_id=me.id).all()

    return render_template('student/dashboard.html', student=me, applications=my_applications)


# Apply for admission
@student.route('/apply', methods=['GET', 'POST'])
def apply():
    if 'student_id' not in session:
        return redirect(url_for('auth.login'))

    error = None

    if request.method == 'POST':
        full_name      = request.form['full_name']
        id_number      = request.form['id_number']
        kcse_results   = request.form['kcse_results']
        kcpe_results   = request.form['kcpe_results']
        course_applied = request.form['course_applied']
        level          = request.form['level']

        # Save application to database
        new_app = Application(
            full_name      = full_name,
            id_number      = id_number,
            kcse_results   = kcse_results,
            kcpe_results   = kcpe_results,
            course_applied = course_applied,
            level          = level,
            status         = 'pending',
            student_id     = session['student_id']
        )
        db.session.add(new_app)
        db.session.commit()

        return redirect(url_for('student.dashboard'))

    # Pre-fill name and ID from the logged-in student
    me = Student.query.get(session['student_id'])
    return render_template('student/apply.html', student=me, error=error)


# View application result
@student.route('/result/<int:app_id>')
def result(app_id):
    if 'student_id' not in session:
        return redirect(url_for('auth.login'))

    application = Application.query.get(app_id)

    # Make sure this application belongs to the logged-in student
    if application.student_id != session['student_id']:
        return redirect(url_for('student.dashboard'))

    return render_template('student/result.html', application=application)
