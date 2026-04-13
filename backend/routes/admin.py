from flask import Blueprint, render_template, redirect, url_for, session
from models.student import Student
from models.application import Application
from models import db

admin = Blueprint('admin', __name__, url_prefix='/admin')


# Admin dashboard
@admin.route('/dashboard')
def dashboard():
    if 'admin_id' not in session:
        return redirect(url_for('auth.login'))

    total_students    = Student.query.count()
    total_applications = Application.query.count()
    pending           = Application.query.filter_by(status='pending').count()
    approved          = Application.query.filter_by(status='approved').count()
    rejected          = Application.query.filter_by(status='rejected').count()

    return render_template('admin/dashboard.html',
        total_students=total_students,
        total_applications=total_applications,
        pending=pending,
        approved=approved,
        rejected=rejected
    )


# View all applications
@admin.route('/applications')
def applications():
    if 'admin_id' not in session:
        return redirect(url_for('auth.login'))

    all_apps = Application.query.order_by(Application.date_submitted.desc()).all()
    return render_template('admin/applications.html', applications=all_apps)


# View single application details
@admin.route('/application/<int:app_id>')
def view_application(app_id):
    if 'admin_id' not in session:
        return redirect(url_for('auth.login'))

    application = Application.query.get(app_id)
    return render_template('admin/view_application.html', application=application)


# Approve application
@admin.route('/approve/<int:app_id>')
def approve(app_id):
    if 'admin_id' not in session:
        return redirect(url_for('auth.login'))

    application = Application.query.get(app_id)
    application.status = 'approved'
    db.session.commit()
    return redirect(url_for('admin.applications'))


# Reject application
@admin.route('/reject/<int:app_id>')
def reject(app_id):
    if 'admin_id' not in session:
        return redirect(url_for('auth.login'))

    application = Application.query.get(app_id)
    application.status = 'rejected'
    db.session.commit()
    return redirect(url_for('admin.applications'))


# View all registered students
@admin.route('/students')
def students():
    if 'admin_id' not in session:
        return redirect(url_for('auth.login'))

    all_students = Student.query.all()
    return render_template('admin/students.html', students=all_students)
