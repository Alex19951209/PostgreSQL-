import os

from app.db import engine
from app.models import Base


def create_tables():
    if not os.getenv("DATABASE_URL"):
        raise RuntimeError(
            "DATABASE_URL is not set. Tables shold be created only with PostgreSQL."
        )
    Base.metadata.create_all(engine)


if __name__ == "__main__":
    create_tables()
