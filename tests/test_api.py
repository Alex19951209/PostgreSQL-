import pytest

import app.main as main
from app.main import create_app
from app.models import Group, Student


@pytest.fixture
def client(monkeypatch, test_session):
    def fake_session_local():
        return test_session

    # Patch SessionLocal used inside app.main
    monkeypatch.setattr(main, "SessionLocal", fake_session_local)

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_groups_requires_max_students(client):
    response = client.get("/groups/")
    assert response.status_code == 400
    assert response.get_json() == {"error": "Query param 'max_students' is required"}


def test_groups_with_max_students(client, test_session):
    # Add group.
    g1 = Group(name="AA-11")
    g2 = Group(name="BB-22")
    test_session.add_all([g1, g2])
    test_session.commit()

    response = client.get("/groups/?max_students=100")
    assert response.status_code == 200

    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) == 2


def test_api_create_student_success(client, test_session):
    group = Group(name="CC-33")
    test_session.add(group)
    test_session.flush()

    group_id = group.id

    response = client.post(
        "/students/",
        json={
            "first_name": "Ivan",
            "last_name": "Shevchenko",
            "group_id": group_id,
        },
    )

    assert response.status_code == 201

    data = response.get_json()
    assert data["id"] is not None
    assert data["first_name"] == "Ivan"
    assert data["last_name"] == "Shevchenko"
    assert data["group_id"] == group_id

    # Check it is really saved.
    db_student = test_session.get(Student, data["id"])
    assert db_student is not None


def test_api_delete_student_success(client, test_session):
    # Add student in DB.
    student = Student(first_name="Ivan", last_name="Shevchenko")
    test_session.add(student)
    test_session.commit()

    response = client.delete(f"/students/{student.id}")
    assert response.status_code == 200

    data = response.get_json()
    assert data["status"] == "deleted"
    assert data["student_id"] == student.id

    assert test_session.get(Student, student.id) is None
