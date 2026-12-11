from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_login import login_required, current_user

from database.database import db
from models.report import ScamReport


report_scam_bp = Blueprint(
    "report_scam",
    __name__,
    url_prefix="/report-scam"
)


@report_scam_bp.route(
    "/",
    methods=["GET", "POST"]
)
@login_required
def report_scam():

    job_title = ""
    company_name = ""
    job_description = ""
    reason = ""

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

        reason = request.form.get(
            "reason",
            ""
        ).strip()


        # -----------------------------
        # VALIDATION
        # -----------------------------

        if not job_title:

            flash(
                "Job title is required.",
                "error"
            )

            return render_template(
                "report_scam.html",
                job_title=job_title,
                company_name=company_name,
                job_description=job_description,
                reason=reason
            )


        if not job_description:

            flash(
                "Job description is required.",
                "error"
            )

            return render_template(
                "report_scam.html",
                job_title=job_title,
                company_name=company_name,
                job_description=job_description,
                reason=reason
            )


        if not reason:

            flash(
                "Please explain why the job appears suspicious.",
                "error"
            )

            return render_template(
                "report_scam.html",
                job_title=job_title,
                company_name=company_name,
                job_description=job_description,
                reason=reason
            )


        # -----------------------------
        # CREATE REPORT
        # -----------------------------

        report = ScamReport(

            user_id=current_user.id,

            job_title=job_title,

            company_name=(
                company_name
                if company_name
                else None
            ),

            job_description=job_description,

            reason=reason,

            status="pending"

        )


        # -----------------------------
        # SAVE REPORT
        # -----------------------------

        db.session.add(report)

        db.session.commit()


        flash(
            "Suspicious job report submitted successfully.",
            "success"
        )


        return redirect(
            url_for(
                "my_scam_reports.my_scam_reports"
            )
        )


    return render_template(
        "report_scam.html",
        job_title=job_title,
        company_name=company_name,
        job_description=job_description,
        reason=reason
    )