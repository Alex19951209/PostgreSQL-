from typing import List, Optional

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
)


class Base(DeclarativeBase):
    pass


class StudentCourse(Base):
    """
    An association object for a many-to-many relationship between Student and Course.

    Represents a student's enrollment in course.
    Each record associates exactly one student with one course.
    """

    __tablename__ = "student_courses"

    student_id: Mapped[int] = mapped_column(
        ForeignKey("students.id"),
        primary_key=True,
    )

    course_id: Mapped[int] = mapped_column(
        ForeignKey("courses.id"),
        primary_key=True,
    )

    student: Mapped["Student"] = relationship(back_populates="student_courses")
    course: Mapped["Course"] = relationship(back_populates="student_courses")


class Group(Base):
    """
    Represents a student group.

    One group can contain multiple students.
    A student can belong to at most one group.
    """

    __tablename__ = "groups"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)

    students: Mapped[List["Student"]] = relationship(back_populates="group")


class Student(Base):
    """
    Represents a student.

    A student may belong to one group and
    may be enrolled in multiple courses.
    """

    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(30), nullable=False)
    last_name: Mapped[str] = mapped_column(String(30), nullable=False)

    group_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("groups.id"),
        nullable=True,
    )
    group: Mapped[Optional["Group"]] = relationship(back_populates="students")

    student_courses: Mapped[List["StudentCourse"]] = relationship(
        back_populates="student",
        cascade="all, delete-orphan",
    )

    courses: Mapped[List["Course"]] = relationship(
        secondary="student_courses",
        viewonly=True,
    )


class Course(Base):
    """
    Represents a course.

    A course can have many students enrolled.
    The course description provides additional information
    about course content.
    """

    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    description: Mapped[Optional[str]] = mapped_column(String(200))

    student_courses: Mapped[List["StudentCourse"]] = relationship(
        back_populates="course",
        cascade="all, delete-orphan",
    )

    students: Mapped[List["Student"]] = relationship(
        secondary="student_courses",
        viewonly=True,
    )
