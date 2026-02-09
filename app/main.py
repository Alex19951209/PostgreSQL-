from flask import Flask, g

from app.api.students import students_bp
from app.db import SessionLocal


def create_app():
    app = Flask(__name__)
    app.json.ensure_ascii = False

    @app.after_request
    def after_request(response):
        if response.mimetype == "application/json":
            response.headers["Content-Type"] = "application/json; charset=utf-8"
        return response

    # Befor request open session
    @app.before_request
    def create_session():
        g.db = SessionLocal()

    # After request close session
    @app.teardown_request
    def shutdown_session(exception=None):
        db = g.pop("db", None)
        if db is not None:
            if exception:
                db.rollback()
            db.close()

    from app.api.courses import courses_bp
    from app.api.groups import groups_bp

    app.register_blueprint(groups_bp, url_prefix="/groups")
    app.register_blueprint(courses_bp, url_prefix="/courses")
    app.register_blueprint(students_bp, url_prefix="/students")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
