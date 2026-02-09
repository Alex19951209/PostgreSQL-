import pytest

from app.models import Course, Group, Student, StudentCourse
from app.queries import (
    add_student,
    add_student_to_course,
    delete_student,
    get_groups_with_max_students,
    get_students_by_course_name,
    remove_student_from_course,
)


@pytest.fixture
def groups(session):
    """Fixtura for croups."""
    group_1 = Group(name="AA-11")
    group_2 = Group(name="BB-22")
    group_3 = Group(name="CC-33")

    session.add_all([group_1, group_2, group_3])
    session.commit()

    return group_1, group_2, group_3


@pytest.fixture
def students(session, groups):
    """fixture for students."""
    group_1, group_2, group_3 = groups

    student_1 = Student(first_name="John", last_name="Sina", group=group_1)
    student_2 = Student(first_name="Jane", last_name="Kolin", group=group_1)
    student_3 = Student(first_name="Mike", last_name="Smit", group=group_2)

    session.add_all([student_1, student_2, student_3])
    session.commit()

    return student_1, student_2, student_3


@pytest.fixture
def courses(session):
    """fixture for courses."""
    math = Course(name="Math", description="Math course")
    biology = Course(name="Biology", description="Biology course")

    session.add_all([math, biology])
    session.commit()

    return math, biology


@pytest.fixture
def student_courses(session, students, courses):
    """fixture for student-courses relationships."""
    student_1, student_2, student_3 = students
    math, biology = courses

    links = [
        StudentCourse(student=student_1, course=math),
        StudentCourse(student=student_2, course=math),
        StudentCourse(student=student_3, course=biology),
    ]

    session.add_all(links)
    session.commit()
    return links


def test_get_groups_with_max_students(session, groups, students):
    result = get_groups_with_max_students(session, max_students=1)
    group_names = {group.name for group in result}

    assert "BB-22" in group_names
    assert "CC-33" in group_names
    assert "AA-11" not in group_names


def test_get_students_by_course_name(session, student_courses):
    result = get_students_by_course_name(session, course_name="Math")
    names = {student.first_name for student in result}

    assert names == {"John", "Jane"}


def test_add_student(session):
    group = Group(name="AA-11")
    session.add(group)
    session.commit()

    student = add_student(
        session,
        first_name="John",
        last_name="Sina",
        group=group,
    )

    assert student.id is not None
    assert student.first_name == "John"
    assert student.last_name == "Sina"


def test_delete_student(session):
    student = Student(first_name="John", last_name="Sina")
    session.add(student)
    session.commit()

    student_id = student.id

    result = delete_student(session, student_id)

    assert result is True
    assert session.get(Student, student_id) is None


def test_delete_nonexistent_student(session):
    result = delete_student(session, student_id=999)
    assert result is False


def test_add_student_to_course(session, students, courses):
    student, *_ = students
    course, _ = courses

    result = add_student_to_course(session, student.id, course.id)

    assert result is True
    assert course in student.courses


def test_add_student_to_course_twice(session, students, courses):
    student, *_ = students
    course, _ = courses

    add_student_to_course(session, student.id, course.id)
    result = add_student_to_course(session, student.id, course.id)

    assert result is True
    assert student.courses.count(course) == 1


def test_remove_student_from_course(session, students, courses):
    student, *_ = students
    course, _ = courses

    add_student_to_course(session, student.id, course.id)

    result = remove_student_from_course(session, student.id, course.id)

    assert result is True
    assert course not in student.courses


def test_remove_student_not_in_course(session, students, courses):
    student, *_ = students
    course, _ = courses

    result = remove_student_from_course(session, student.id, course.id)

    assert result is False
