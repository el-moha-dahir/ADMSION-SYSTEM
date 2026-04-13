from flask import Blueprint, render_template, request, redirect, url_for, session
from models.student import Student
from models.admin import Admin
from models import db

auth = Blueprint('auth', __name__)


# Show login page
@auth.route('/login', methods=['GET', 'POST'])
def login():
    error = None

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        role     = request.form['role']

        if role == 'student':
            # Look up student using ID number as username
            found = Student.query.filter_by(id_number=username, password=password).first()
            if found:
                session['student_id']   = found.id
                session['student_name'] = found.full_name
                return redirect(url_for('student.dashboard'))
            else:
                error = "Incorrect ID number or password. Please try again."

        elif role == 'admin':
            found = Admin.query.filter_by(username=username, password=password).first()
            if found:
                session['admin_id'] = found.id
                return redirect(url_for('admin.dashboard'))
            else:
                error = "Incorrect admin username or password."

    return render_template('auth/login.html', error=error)


# Signup page — students only
@auth.route('/signup', methods=['GET', 'POST'])
def signup():
    error = None

    if request.method == 'POST':
        full_name = request.form['full_name']
        id_number = request.form['id_number']
        email     = request.form['email']
        phone     = request.form['phone']
        password  = request.form['password']

        # Check if this ID number is already registered
        already_exists = Student.query.filter_by(id_number=id_number).first()
        if already_exists:
            error = "An account with this ID number already exists."
        else:
            new_student = Student(
                full_name=full_name,
                id_number=id_number,
                email=email,
                phone=phone,
                password=password
            )
            db.session.add(new_student)
            db.session.commit()
            return redirect(url_for('auth.login'))

    return render_template('auth/signup.html', error=error)


# Logout — clear session
@auth.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))
