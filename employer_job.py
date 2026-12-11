from database.database import db


class EmployerJob(db.Model):

    __tablename__ = "employer_jobs"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    employer_id = db.Column(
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
        nullable=False
    )

    job_description = db.Column(
        db.Text,
        nullable=False
    )

    location = db.Column(
        db.String(200),
        nullable=True
    )

    salary = db.Column(
        db.String(100),
        nullable=True
    )

    job_type = db.Column(
        db.String(50),
        nullable=True
    )

    status = db.Column(
        db.String(30),
        default="pending",
        nullable=False
    )

    risk_score = db.Column(
        db.Integer,
        default=0,
        nullable=False
    )

    risk_level = db.Column(
        db.String(30),
        default="Not Analyzed",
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