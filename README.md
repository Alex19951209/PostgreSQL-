# Task 10 — SQLAlchemy + Flask REST API + PostgreSQL

Application for inserting/selecting/updating/deleting data in a database using **SQLAlchemy ORM** and **Flask REST API**.

This version also uses **Alembic migrations** to manage database schema changes.

## ✅ Requirements

- Python 3.13+
- PostgreSQL 15+
- Dependencies installed from `pyproject.toml`

---

## 📦 Install dependencies (uv)

Install main + dev dependencies (pytest, alembic, etc.):

```bash
uv sync --dev
```

🐘 PostgreSQL setup
1) Create user and database:
  psql -U postgres -f sql/01_create_user_and_db.sql

  This script creates:
  user: admin_user
  password: 1111
  database: students_db

🧱 Database schema (Alembic migrations)
Apply migrations (create tables):
    uv run alembic upgrade head

Create a new migration
After updating ORM models in app/models.py, generate a new migration:
    uv run alembic revision --autogenerate -m "migration message"

Then apply it:
    uv run alembic upgrade head


2) 🗂 Optional: create tables using SQL file:
    The file below is kept for the task requirements (legacy option):
        psql -U admin_user -d students_db -f sql/02_create_tables.sql


🌱 Seed database

Generate random test data:
  10 groups
  10 courses
  200 students
  random many-to-many student-course relations (1–3 courses per student)
  Run:
    python -m app.seed

✅ Run tests:
  uv run pytest -q

🚀 Run Flask API:
  python -m app.main

By default the API runs on:
  http://127.0.0.1:5000

📌 Project structure
app/
  api/
    courses.py
    groups.py
    students.py
  create_tables.py
  db.py
  main.py
  models.py
  queries.py
  seed.py

alembic/
  versions/
alembic.ini

sql/
  01_create_user_and_db.sql
  02_create_tables.sql

tests/
  test_api.py
  test_models.py
  test_queries.py
  conftest.py

🧠 ORM Queries implemented:
  Find all groups with student count <= N
  Find all students by course name
  Add new student
  Delete student by id
  Add student to course
  Remove student from course
