from app.models import Course, Group, Student, StudentCourse


def test_models_work(session):
    group = Group(name="AB-12")

    student = Student(
        first_name="John",
        last_name="Smith",
        group=group,
    )

    course = Course(
        name="Math",
        description="A mathematics course",
    )

    link = StudentCourse(student=student, course=course)

    session.add_all([student, course, link])
    session.commit()

    assert group.id is not None
    assert student.id is not None
    assert course.id is not None

    # one-to-many
    assert student.group.name == "AB-12"
    assert student in group.students

    # many-to-many
    assert course in student.courses
    assert student in course.students
