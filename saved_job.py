from database.database import db


class SavedJob(db.Model):
    __tablename__ = "saved_jobs"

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

    job_url = db.Column(
        db.String(1000),
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )