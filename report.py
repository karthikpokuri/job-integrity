from database.database import db


class ScamReport(db.Model):

    __tablename__ = "scam_reports"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    job_title = db.Column(
        db.String(200),
        nullable=False
    )

    company_name = db.Column(
        db.String(200),
        nullable=True
    )

    job_description = db.Column(
        db.Text,
        nullable=False
    )

    reason = db.Column(
        db.Text,
        nullable=False
    )

    status = db.Column(
        db.String(30),
        default="pending",
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )