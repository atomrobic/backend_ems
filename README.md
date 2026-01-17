🚀 Employee Management System (Django Backend)

A robust Django REST Framework backend for managing employees using dynamic forms, JWT authentication, and flexible JSON-based data storage.

Designed to work seamlessly with modern frontend frameworks like Angular / React.

📌 Overview

The Employee Management System allows administrators to:

Design custom employee forms

Store employee data dynamically (schema-less)

Perform secure CRUD operations

Expose a clean REST API for frontend integration

✨ Key Features
🔐 Authentication & Security

User registration & login

JWT-based authentication (access tokens)

Change password (email + old password verification)

User profile API

Protected endpoints with permissions

🧱 Dynamic Form Engine

Create reusable employee forms

Field types:

Text

Number

Date

Email

Password

Field ordering support

Required field validation

👤 Employee Management

Create employees using dynamic forms

Update employee records

Delete employees

List all employees

Flexible JSON-based data storage

🔍 Search & Filtering

Global search

Dynamic field-based filtering

🔌 REST API

Clean, RESTful endpoints

Frontend-friendly responses

CORS enabled for cross-domain access

🛠 Technology Stack
Layer	Technology
Backend	Django
API	Django REST Framework
Authentication	JWT (SimpleJWT)
Database	SQLite / PostgreSQL
Language	Python
⚙️ Installation & Setup
1️⃣ Clone Repository
git clone <repository_url>
cd employee_management

2️⃣ Create Virtual Environment
python -m venv venv

3️⃣ Activate Environment

Windows

venv\Scripts\activate


macOS / Linux

source venv/bin/activate

4️⃣ Install Dependencies
pip install -r requirements.txt

5️⃣ Apply Migrations
python manage.py migrate

6️⃣ Create Admin User (Optional)
python manage.py createsuperuser

▶️ Running the Server
python manage.py runserver


Access APIs at:

http://127.0.0.1:8000/


Admin panel:

http://127.0.0.1:8000/admin/

📂 Project Structure
employee_management/
├── manage.py
├── requirements.txt
├── db.sqlite3
│
├── employee_management/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── employee/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializer.py
│   ├── views.py
│   ├── urls.py
│   ├── tests.py
│   └── migrations/
│       └── 0001_initial.py
│
└── README.md

🔗 API Overview
🔐 Authentication

Method	Endpoint	Description

POST	/api/auth/register/	Register user

POST	/api/auth/login/	Login (JWT)

POST	/api/auth/change-password/	Change password

GET	/api/auth/profile/	User profile

🧱 Forms
Method	Endpoint	Description

GET	/api/forms/	List forms

POST	/api/forms/create/	Create form

GET	/api/forms/<id>/	Form details

👤 Employees
Method	Endpoint	Description

POST	/api/employees/create/	Create employee

GET	/api/employees/	List employees

PUT	/api/employees/<id>/update/	Update employee

DELETE	/api/employees/<id>/delete/	Delete employee