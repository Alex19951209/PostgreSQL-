from flask import Blueprint, g, jsonify, request

from app.queries import get_groups_with_max_students

groups_bp = Blueprint("groups", __name__)


@groups_bp.get("/")
def groups_list():
    max_students = request.args.get("max_students", type=int)

    if max_students is None:
        return jsonify({"error": "Query param 'max_students' is required"}), 400

    groups = get_groups_with_max_students(g.db, max_students=max_students)

    data = [{"id": g.id, "name": g.name} for g in groups]
    return jsonify(data), 200
