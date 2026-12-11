from database.database import db


class Scan(db.Model):
    __tablename__ = "scans"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    job_text = db.Column(
        db.Text,
        nullable=False
    )

    risk_score = db.Column(
        db.Integer,
        nullable=False
    )

    risk_level = db.Column(
        db.String(30),
        nullable=False
    )

    risk_factors = db.Column(
        db.Text,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )