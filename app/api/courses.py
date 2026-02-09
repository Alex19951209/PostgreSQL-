from flask import Blueprint, g, jsonify

from app.queries import get_students_by_course_name

courses_bp = Blueprint("courses", __name__)


@courses_bp.get("/<string:course_name>/students")
def course_students(course_name: str):
    students = get_students_by_course_name(g.db, course_name=course_name)

    data = [
        {
            "id": s.id,
            "first_name": s.first_name,
            "last_name": s.last_name,
            "group_id": s.group_id,
        }
        for s in students
    ]

    return jsonify(data), 200
