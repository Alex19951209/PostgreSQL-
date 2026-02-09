from flask import Blueprint, g, jsonify, request

from app.models import Group, Student
from app.queries import (
    add_student_to_course,
    delete_student,
    remove_student_from_course,
)

students_bp = Blueprint("students", __name__)


@students_bp.post("/")
def create_student():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "JSON body is required"}), 400

    first_name = data.get("first_name")
    last_name = data.get("last_name")
    group_id = data.get("group_id")

    if not first_name or not last_name:
        return jsonify(
            {"error": "Fields 'first_name' and 'last_name' are required"}
        ), 400

    if group_id is not None:
        if not isinstance(group_id, int):
            return jsonify({"error": "'group_id' must be an integer or null"}), 400

        group = g.db.get(Group, group_id)
        if not group:
            return jsonify({"error": f"Group with id={group_id} not found"}), 404

    student = Student(
        first_name=first_name,
        last_name=last_name,
        group_id=group_id,
    )

    g.db.add(student)
    g.db.flush()

    return jsonify(
        {
            "id": student.id,
            "first_name": student.first_name,
            "last_name": student.last_name,
            "group_id": student.group_id,
        }
    ), 201


@students_bp.delete("/<int:student_id>")
def delete_student_by_id(student_id: int):
    result = delete_student(g.db, student_id)

    if not result:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"status": "deleted", "student_id": student_id}), 200


@students_bp.post("/<int:student_id>/courses/<int:course_id>")
def add_course_to_student(student_id: int, course_id: int):
    result = add_student_to_course(g.db, student_id=student_id, course_id=course_id)

    if not result:
        return jsonify({"error": "Student or course not found"}), 404

    return jsonify(
        {"status": "added", "student_id": student_id, "course_id": course_id}
    ), 200


@students_bp.delete("/<int:student_id>/courses/<int:course_id>")
def remove_course_from_student(student_id: int, course_id: int):
    result = remove_student_from_course(
        g.db, student_id=student_id, course_id=course_id
    )

    if not result:
        return jsonify({"error": "Student is not enrolled in this course"}), 404

    return jsonify(
        {"status": "removed", "student_id": student_id, "course_id": course_id}
    ), 200
