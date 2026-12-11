from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_login import (
    login_required,
    current_user
)

from database.database import db
from models.employer_job import EmployerJob

from services.detection_engine import analyze_job

import json


employer_bp = Blueprint(
    "employer",
    __name__,
    url_prefix="/employer"
)


def employer_required():

    return (
        current_user.is_authenticated
        and current_user.role == "employer"
    )


def employer_access_denied():

    flash(
        "Employer access is required.",
        "error"
    )

    return redirect(
        url_for("dashboard.dashboard")
    )


@employer_bp.route("/")
@login_required
def employer_dashboard():

    if not employer_required():
        return employer_access_denied()

    jobs = (
        EmployerJob.query
        .filter_by(
            employer_id=current_user.id
        )
        .order_by(
            EmployerJob.created_at.desc()
        )
        .all()
    )

    total_jobs = len(jobs)

    high_risk = sum(
        1
        for job in jobs
        if job.risk_level == "High Risk"
    )

    medium_risk = sum(
        1
        for job in jobs
        if job.risk_level == "Medium Risk"
    )

    low_risk = sum(
        1
        for job in jobs
        if job.risk_level == "Low Risk"
    )

    return render_template(
        "employer.html",
        jobs=jobs,
        total_jobs=total_jobs,
        high_risk=high_risk,
        medium_risk=medium_risk,
        low_risk=low_risk
    )


@employer_bp.route(
    "/post",
    methods=["GET", "POST"]
)
@login_required
def post_job():

    if not employer_required():
        return employer_access_denied()

    if request.method == "POST":

        job_title = request.form.get(
            "job_title",
            ""
        ).strip()

        company_name = request.form.get(
            "company_name",
            ""
        ).strip()

        job_description = request.form.get(
            "job_description",
            ""
        ).strip()

        location = request.form.get(
            "location",
            ""
        ).strip()

        salary = request.form.get(
            "salary",
            ""
        ).strip()

        job_type = request.form.get(
            "job_type",
            ""
        ).strip()

        if not job_title:

            flash(
                "Job title is required.",
                "error"
            )

            return render_template(
                "employer_post.html"
            )

        if not company_name:

            flash(
                "Company name is required.",
                "error"
            )

            return render_template(
                "employer_post.html"
            )

        if not job_description:

            flash(
                "Job description is required.",
                "error"
            )

            return render_template(
                "employer_post.html"
            )

        analysis_text = (
            "Job Title: "
            + job_title
            + "\nCompany Name: "
            + company_name
            + "\nJob Description:\n"
            + job_description
        )

        if salary:

            analysis_text += (
                "\nSalary: "
                + salary
            )

        result = analyze_job(
            analysis_text
        )

        job = EmployerJob(

            employer_id=current_user.id,

            job_title=job_title,

            company_name=company_name,

            job_description=job_description,

            location=location or None,

            salary=salary or None,

            job_type=job_type or None,

            status="pending",

            risk_score=result["risk_score"],

            risk_level=result["risk_level"],

            risk_factors=json.dumps(
                result["risk_factors"]
            )
        )

        db.session.add(job)

        db.session.commit()

        flash(
            "Job posted and analyzed successfully.",
            "success"
        )

        return redirect(
            url_for(
                "employer.employer_dashboard"
            )
        )

    return render_template(
        "employer_post.html"
    )