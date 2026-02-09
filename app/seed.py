import os
import random
import string

from faker import Faker

from app.db import SessionLocal
from app.models import Course, Group, Student, StudentCourse

FAKERS = [
    Faker("en_US"),  # USA
    Faker("ja_JP"),  # Japan
    Faker("hi_IN"),  # India
    Faker("uk_UA"),  # Ukraine
]


def random_faker():
    return random.choice(FAKERS)


COURSE_DATA = [
    ("Math", "Math course"),
    ("Biology", "Biology course"),
    ("Physics", "Physics course"),
    ("History", "History course"),
    ("Chemistry", "Chemistry course"),
    ("English", "English course"),
    ("Geography", "Geography course"),
    ("IT", "IT course"),
    ("Economics", "Economics course"),
    ("Art", "Art course"),
]


def seed():
    if not os.getenv("DATABASE_URL"):
        raise RuntimeError(
            "DATABASE_URL is not set. Seed should be run only with PostgreSQL."
        )

    session = SessionLocal()

    try:
        # cleanuo before seed
        session.query(StudentCourse).delete()
        session.query(Student).delete()
        session.query(Group).delete()
        session.query(Course).delete()
        session.commit()

        # groups.
        groups = []
        for _ in range(10):
            name = (
                "".join(random.choices(string.ascii_uppercase, k=2))
                + "-"
                + str(random.randint(10, 99))
            )
            groups.append(Group(name=name))

        session.add_all(groups)
        session.commit()

        # coursses
        courses = [Course(name=n, description=d) for n, d in COURSE_DATA]
        session.add_all(courses)
        session.commit()

        # students
        students = []
        for _ in range(200):
            faker = random_faker()
            full_name = faker.name().split(" ", 1)
            students.append(
                Student(
                    first_name=full_name[0],
                    last_name=full_name[1] if len(full_name) > 1 else "",
                    group=random.choice(groups + [None]),
                )
            )

        session.add_all(students)
        session.commit()

        # student_courses
        student_courses = []

        for student in students:
            for course in random.sample(courses, random.randint(1, 3)):
                student_courses.append(
                    StudentCourse(
                        student_id=student.id,
                        course_id=course.id,
                    )
                )

        session.add_all(student_courses)
        session.commit()

    finally:
        session.close()


if __name__ == "__main__":
    seed()
