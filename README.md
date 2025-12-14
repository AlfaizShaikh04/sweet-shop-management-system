🍬 Sweet Shop Management System

A full-stack Sweet Shop Management System built using Python, FastAPI, SQLAlchemy, and JWT authentication, following Test-Driven Development (TDD) and Software Craftsmanship principles.

This project was developed as part of the Incubyte – Software Craftsperson Internship Assessment.



📌 Features
🔐 Authentication & Authorization

User registration and login

JWT-based authentication

Role-based access control (User / Admin)


🍭 Sweet Management

Add new sweets (Admin only)

List all available sweets

Search sweets by:

Name

Category

Price range

Purchase sweets (reduces stock)

Prevent purchase when stock is zero



🧪 Quality & Engineering Practices

Test-Driven Development (pytest)

Clean architecture (service layer separation)

Database-backed persistence (SQLite + SQLAlchemy)

Proper DB session management (no connection leaks)

RESTful API with Swagger documentation



🛠️ Tech Stack
Layer	Technology
Backend	Python 3
API Framework	FastAPI
Database	SQLite
ORM	SQLAlchemy
Authentication	JWT (python-jose)
Password Hashing	passlib (bcrypt)
Testing	pytest
API Docs	Swagger / OpenAPI
Version Control	Git


📂 Project Structure
Sweet Shop/
│
├── app/
│   ├── api/
│   │   ├── auth_routes.py
│   │   └── sweet_routes.py
│   ├── auth/
│   │   ├── service.py
│   │   ├── jwt.py
│   │   └── dependencies.py
│   ├── sweets/
│   │   └── service.py
│   ├── database.py
│   ├── models.py
│   └── main.py
│
├── tests/
│   ├── test_auth_service.py
│   └── test_sweet_service.py
│
├── requirements.txt
├── README.md
└── .gitignore

⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone <your-repo-url>
cd Sweet-Shop

2️⃣ Create & Activate Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run Tests
pytest


✅ All tests should pass.

🚀 Run the Application
uvicorn app.main:app --reload


Open in browser:

👉 Swagger UI:

http://127.0.0.1:8000/docs

🔑 API Usage (Quick Guide)
🔹 Register

POST /api/auth/register

{
  "email": "user@test.com",
  "password": "password123"
}

🔹 Login

POST /api/auth/login

➡ Returns JWT access token.

🔹 Authorize

Click Authorize 🔒 in Swagger and enter:

Bearer <access_token>

🔹 Protected APIs

GET /api/sweets

POST /api/sweets (Admin only)

POST /api/sweets/{id}/purchase

GET /api/sweets/search


🧪 Testing

All core business logic is covered by unit tests

Tests reset the database before each run to ensure isolation

Followed Red → Green → Refactor TDD cycle

Run:

pytest --cache-clear
pytest


🤖 My AI Usage (Mandatory)
AI Tools Used

ChatGPT (OpenAI)

How AI Was Used

Designing initial project structure

Brainstorming API endpoint design

Writing and refining unit tests

Debugging SQLAlchemy session and pooling issues

Refactoring code for clean architecture

Improving JWT authentication implementation

Reflection

AI significantly improved development speed and helped in debugging complex ORM and authentication issues.
All code was reviewed, understood, and manually refined to ensure correctness, maintainability, and alignment with software craftsmanship principles.


📸 Screenshots

Swagger API documentation (/docs)

Auth & Sweets endpoints with JWT authorization

(Screenshots can be added here if required)


✅ Conclusion

This project demonstrates:

Strong backend fundamentals

Clean coding practices

Test-driven mindset

Secure and scalable API design

Responsible and transparent AI usage

👤 Author

Shaikh Alfaiz
Software Craftsperson Intern Applicant
📍 India