from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from database.database import db
from models.saved_job import SavedJob


saved_jobs_bp = Blueprint(
    "saved_jobs",
    __name__,
    url_prefix="/saved-jobs"
)


@saved_jobs_bp.route("/")
@login_required
def saved_jobs():
    jobs = (
        SavedJob.query
        .filter_by(user_id=current_user.id)
        .order_by(SavedJob.created_at.desc())
        .all()
    )

    return render_template(
        "saved_jobs.html",
        jobs=jobs
    )


@saved_jobs_bp.route("/save", methods=["POST"])
@login_required
def save_job():
    job_title = request.form.get("job_title", "").strip()
    company_name = request.form.get("company_name", "").strip()
    job_description = request.form.get("job_description", "").strip()
    job_url = request.form.get("job_url", "").strip()

    if not job_title:
        flash("Job title is required.", "error")
        return redirect(url_for("dashboard.dashboard"))

    if not job_description:
        flash("Job description is required.", "error")
        return redirect(url_for("dashboard.dashboard"))

    existing_job = (
        SavedJob.query
        .filter_by(
            user_id=current_user.id,
            job_title=job_title,
            company_name=company_name
        )
        .first()
    )

    if existing_job:
        flash("This job is already saved.", "error")
        return redirect(url_for("saved_jobs.saved_jobs"))

    job = SavedJob(
        user_id=current_user.id,
        job_title=job_title,
        company_name=company_name,
        job_description=job_description,
        job_url=job_url
    )

    db.session.add(job)
    db.session.commit()

    flash("Job saved successfully.", "success")

    return redirect(
        url_for("saved_jobs.saved_jobs")
    )


@saved_jobs_bp.route(
    "/delete/<int:job_id>",
    methods=["POST"]
)
@login_required
def delete_job(job_id):

    job = (
        SavedJob.query
        .filter_by(
            id=job_id,
            user_id=current_user.id
        )
        .first_or_404()
    )

    db.session.delete(job)
    db.session.commit()

    flash(
        "Saved job removed successfully.",
        "success"
    )

    return redirect(
        url_for("saved_jobs.saved_jobs")
    )