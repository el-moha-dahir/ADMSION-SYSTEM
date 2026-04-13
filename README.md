# Student Admission Management System
### Garissa University College — IT Project

---

## What This System Does

A simple web-based system that digitizes the student admission process.

- Students create an account, submit an admission application, and track their result
- Administrators log in to review applications and approve or reject them
- Status updates are reflected instantly on the student dashboard

---

## How To Run It

### Step 1 — Make sure Python is installed
Download from: https://www.python.org

### Step 2 — Install the required libraries
Open your terminal inside the `backend` folder and run:

```
pip install flask flask-sqlalchemy werkzeug
```

### Step 3 — Run the app

```
python app.py
```

### Step 4 — Open in your browser

```
http://127.0.0.1:5000
```

---

## Default Admin Login

When the app runs for the first time it creates a default admin automatically.

- **Username:** admin
- **Password:** admin123

---

## How To Use

### As a Student:
1. Go to the login page and click "Register here"
2. Fill in your name, ID number, email, phone, and password
3. Log in using your ID number and password
4. Click "Apply Now" to submit an admission application
5. Click "View" on your application to check the result

### As an Administrator:
1. On the login page select "Administrator" from the dropdown
2. Username: admin | Password: admin123
3. Go to "Applications" to see all submissions
4. Click "View" to open full details, then "Approve" or "Reject"
5. Go to "Students" to see all registered accounts

---

## Project Structure

```
student-admission-management-system/
│
├── backend/
│   ├── app.py                  ← Start here (main Flask app)
│   ├── models/
│   │   ├── student.py          ← Student table
│   │   ├── application.py      ← Application table
│   │   └── admin.py            ← Admin table
│   ├── routes/
│   │   ├── auth.py             ← Login and signup logic
│   │   ├── student.py          ← Student pages
│   │   └── admin.py            ← Admin pages
│   └── requirements.txt
│
├── frontend/
│   ├── templates/
│   │   ├── auth/               ← login.html, signup.html
│   │   ├── student/            ← dashboard, apply, result
│   │   └── admin/              ← dashboard, applications, students, view
│   └── static/
│       └── css/style.css       ← All styling
│
└── README.md
```

---

## Technologies Used

- **Python** — main programming language
- **Flask** — web framework
- **SQLite** — database (auto-created as instance/database.db)
- **Flask-SQLAlchemy** — ORM to manage the database using Python
- **HTML & CSS** — frontend pages and styling

---

## Built By
Sheikh Mohammed Khassim
Diploma in Information Technology — Garissa University College
