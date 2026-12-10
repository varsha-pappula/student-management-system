# Student Management System

## About the Project

The Student Management System is a web application developed using Python and Django to manage student information, courses, and attendance records.

## Technologies Used

- **Programming Language:** Python
- **Backend Framework:** Django 6.1.3
- **Database:** MySQL
- **Frontend:** HTML, CSS
- **CSS Framework:** Bootstrap 5.3.3
- **Image Processing:** Pillow
- **Environment Variables:** python-dotenv
- **Version Control:** Git and GitHub

## Features

- **Student Management:** Add, view, edit, and manage student details.
- **Course Management:** Add and manage courses.
- **Attendance Management:** Record and manage student attendance.
- **Attendance Reports:** View attendance reports.
- **Monthly Attendance Report:** View student attendance for a selected month.
- **Student Details:** View individual student information.

## Project Structure

```text
StudentManagement/
│
├── config/
├── students/
│   ├── migrations/
│   ├── templates/
│   └── static/
│
├── media/
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/varsha-pappula/student-management-system.git
```

### 2. Navigate to the Project Folder

```bash
cd student-management-system
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment (Windows PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Required Packages

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root and configure the following variables:

- SECRET_KEY
- DB_NAME
- DB_USER
- DB_PASSWORD
- DB_HOST
- DB_PORT

Do not upload your `.env` file to GitHub.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

## Developer

**GitHub:** https://github.com/varsha-pappula

