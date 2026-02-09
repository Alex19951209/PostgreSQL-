from sqlalchemy import func

from app.models import Course, Group, Student, StudentCourse


def get_groups_with_max_students(session, max_students: int):
    """Find all groups in which the number of students ≤ N."""
    return (
        session.query(Group)
        .outerjoin(Group.students)
        .group_by(Group.id)
        .having(func.count(Student.id) <= max_students)
        .all()
    )


def get_students_by_course_name(session, course_name: str):
    """Find all students belonging to a course with a given name."""
    return (
        session.query(Student)
        .join(StudentCourse)
        .join(Course)
        .filter(Course.name == course_name)
        .all()
    )


def add_student(session, first_name: str, last_name: str, group=None):
    """add student."""
    student = Student(
        first_name=first_name,
        last_name=last_name,
        group=group,
    )
    session.add(student)
    session.commit()
    return student


def delete_student(session, student_id: int) -> bool:
    """delete student."""
    student = session.get(Student, student_id)

    if not student:
        return False

    session.delete(student)
    session.commit()
    return True


def add_student_to_course(
    session,
    student_id: int,
    course_id: int,
) -> bool:
    """add student to course."""
    student = session.get(Student, student_id)
    course = session.get(Course, course_id)

    if not student or not course:
        return False

    exists = (
        session.query(StudentCourse)
        .filter_by(student_id=student_id, course_id=course_id)
        .first()
    )

    if not exists:
        session.add(StudentCourse(student=student, course=course))
        session.commit()

    return True


def remove_student_from_course(
    session,
    student_id: int,
    course_id: int,
) -> bool:
    """remove student from course."""
    link = (
        session.query(StudentCourse)
        .filter_by(student_id=student_id, course_id=course_id)
        .first()
    )

    if not link:
        return False

    session.delete(link)
    session.commit()
    return True
