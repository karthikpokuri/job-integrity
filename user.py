from database.database import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(150),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    job_integrity_id = db.Column(
        db.String(20),
        unique=True,
        nullable=True
    )

    role = db.Column(
        db.String(20),
        default="job_seeker",
        nullable=False
    )

    safety_alerts = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    analysis_updates = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    @staticmethod
    def generate_job_integrity_id():
        last_user = (
            User.query
            .order_by(User.id.desc())
            .first()
        )

        if not last_user or not last_user.job_integrity_id:
            return "JI-1001"

        try:
            last_number = int(
                last_user.job_integrity_id.replace(
                    "JI-",
                    ""
                )
            )

            return f"JI-{last_number + 1:04d}"

        except (ValueError, AttributeError):
            return "JI-1001"

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(
            self.password_hash,
            password
        )