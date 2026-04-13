from flask import Flask, redirect, url_for
from models import db
import os
app = Flask(
    __name__,
    template_folder='../frontend/templates',
    static_folder='../frontend/static'
)
# App settings
app.secret_key = "admissionSystem2026"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# Start database
db.init_a
# Register all route blueprints
from routes.auth import auth
from routes.student import student
from routes.admin import admin
app.register_blueprint(auth)
app.register_blueprint(student)
app.register_blueprint(admin)
# Home redirects to login
@app.route('/')
def home():
    return redirect(url_for('auth.login'))
# Create tables and default admin on first run
with app.app_context():
    db.create_all()
    from models.admin import Admin
    if not Admin.query.first():
        default_admin = Admin(username="admin", password="admin123")
        db.session.add(default_admin)
        db.session.commit()
        print("Admin created — username: admin | password: admin123")

if __name__ == '__main__':
    app.run(debug=True)
