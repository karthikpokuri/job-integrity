from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash,
    request
)

from flask_login import login_required, current_user

from models.user import User
from models.scan import Scan
from models.report import ScamReport
from models.saved_job import SavedJob
from models.employer_job import EmployerJob
from models.activity_log import ActivityLog

from database.database import db


admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin"
)


# =========================================================
# ACTIVITY LOGGER
# =========================================================

def log_activity(user_id, action, details=None):
    activity = ActivityLog(
        user_id=user_id,
        action=action,
        details=details
    )

    db.session.add(activity)


# =========================================================
# ADMIN ACCESS
# =========================================================

def admin_required():
    return (
        current_user.is_authenticated
        and current_user.role == "admin"
    )


def admin_access_denied():
    flash(
        "You do not have permission to access the Admin Panel.",
        "error"
    )

    return redirect(
        url_for("dashboard.dashboard")
    )


# =========================================================
# ADMIN DASHBOARD
# =========================================================

@admin_bp.route("/")
@login_required
def admin_dashboard():

    if not admin_required():
        return admin_access_denied()

    total_users = User.query.count()

    total_scans = Scan.query.count()

    high_risk_scans = Scan.query.filter(
        Scan.risk_score >= 60
    ).count()

    medium_risk_scans = Scan.query.filter(
        Scan.risk_score >= 30,
        Scan.risk_score < 60
    ).count()

    low_risk_scans = Scan.query.filter(
        Scan.risk_score < 30
    ).count()

    pending_reports = ScamReport.query.filter_by(
        status="pending"
    ).count()

    reviewing_reports = ScamReport.query.filter_by(
        status="reviewing"
    ).count()

    confirmed_reports = ScamReport.query.filter_by(
        status="confirmed"
    ).count()

    dismissed_reports = ScamReport.query.filter_by(
        status="dismissed"
    ).count()

    total_scam_reports = ScamReport.query.count()

    recent_reports = (
        ScamReport.query
        .order_by(
            ScamReport.created_at.desc()
        )
        .limit(10)
        .all()
    )

    recent_scans = (
        Scan.query
        .order_by(
            Scan.created_at.desc()
        )
        .limit(10)
        .all()
    )

    return render_template(
        "admin.html",
        total_users=total_users,
        total_scans=total_scans,
        high_risk_scans=high_risk_scans,
        medium_risk_scans=medium_risk_scans,
        low_risk_scans=low_risk_scans,
        pending_reports=pending_reports,
        reviewing_reports=reviewing_reports,
        confirmed_reports=confirmed_reports,
        dismissed_reports=dismissed_reports,
        total_scam_reports=total_scam_reports,
        recent_reports=recent_reports,
        recent_scans=recent_scans
    )


# =========================================================
# ADMIN REPORTS
# =========================================================

@admin_bp.route("/reports")
@login_required
def admin_reports():

    if not admin_required():
        return admin_access_denied()

    status_filter = request.args.get(
        "status",
        ""
    ).strip().lower()

    allowed_statuses = [
        "pending",
        "reviewing",
        "confirmed",
        "dismissed"
    ]

    query = ScamReport.query
    query = ScamReport.query

    if status_filter in allowed_statuses:
        query = query.filter_by(
            status=status_filter
        )

    reports = (
        query
        .order_by(
            ScamReport.created_at.desc(),
            ScamReport.id.desc()
        )
        .all()
    )
   

    # -----------------------------------------------------
    # REPORTER DETAILS
    # -----------------------------------------------------
    # Each report gets its reporter information.
    # The database user ID remains internal.
    # Admin UI can display:
    # Name
    # Email
    # Job Integrity ID
    # -----------------------------------------------------

    reporter_map = {}

    for report in reports:
        reporter = User.query.get(report.user_id)

        if reporter:
            reporter_map[report.user_id] = {
                "name": reporter.name,
                "email": reporter.email,
                "job_integrity_id": (
                    reporter.job_integrity_id
                    or "JI-PENDING"
                )
            }

    return render_template(
        "admin_reports.html",
        reports=reports,
        status_filter=status_filter,
        reporter_map=reporter_map
    )


# =========================================================
# UPDATE REPORT STATUS
# =========================================================

@admin_bp.route(
    "/reports/<int:report_id>/status",
    methods=["POST"]
)
@login_required
def update_report_status(report_id):

    if not admin_required():
        return admin_access_denied()

    report = ScamReport.query.get_or_404(
        report_id
    )

    status = request.form.get(
        "status",
        ""
    ).strip().lower()

    allowed_statuses = [
        "pending",
        "reviewing",
        "confirmed",
        "dismissed"
    ]

    if status not in allowed_statuses:

        flash(
            "Invalid report status.",
            "error"
        )

        return redirect(
            url_for(
                "admin.admin_reports"
            )
        )

    report.status = status

    db.session.commit()

    flash(
        "Scam report status updated successfully.",
        "success"
    )

    return redirect(
        url_for(
            "admin.admin_reports"
        )
    )


# =========================================================
# ADMIN USERS
# =========================================================

@admin_bp.route("/users")
@login_required
def admin_users():

    if not admin_required():
        return admin_access_denied()

    users = (
        User.query
        .order_by(
            User.created_at.desc()
        )
        .all()
    )

    return render_template(
        "admin_users.html",
        users=users
    )


# =========================================================
# USER DETAILS
# =========================================================

@admin_bp.route("/users/<int:user_id>")
@login_required
def admin_user_detail(user_id):

    if not admin_required():
        return admin_access_denied()

    user = User.query.get_or_404(
        user_id
    )

    # -----------------------------------------------------
    # USER SCANS
    # -----------------------------------------------------

    scans = (
        Scan.query
        .filter_by(
            user_id=user.id
        )
        .order_by(
            Scan.created_at.desc()
        )
        .all()
    )

    # -----------------------------------------------------
    # USER SCAM REPORTS
    # -----------------------------------------------------

    scam_reports = (
        ScamReport.query
        .filter_by(
            user_id=user.id
        )
        .order_by(
            ScamReport.created_at.desc()
        )
        .all()
    )

    # -----------------------------------------------------
    # SAVED JOBS
    # -----------------------------------------------------

    saved_jobs = (
        SavedJob.query
        .filter_by(
            user_id=user.id
        )
        .order_by(
            SavedJob.created_at.desc()
        )
        .all()
    )

    # -----------------------------------------------------
    # EMPLOYER JOBS
    # -----------------------------------------------------

    employer_jobs = (
        EmployerJob.query
        .filter_by(
            employer_id=user.id
        )
        .order_by(
            EmployerJob.created_at.desc()
        )
        .all()
    )

    # -----------------------------------------------------
    # ACTIVITY LOGS
    # -----------------------------------------------------

    activity_logs = (
        ActivityLog.query
        .filter_by(
            user_id=user.id
        )
        .order_by(
            ActivityLog.created_at.desc()
        )
        .all()
    )

    # -----------------------------------------------------
    # LAST ACTIVITY
    # -----------------------------------------------------

    activity_dates = []

    if user.created_at:
        activity_dates.append(
            user.created_at
        )

    for activity in activity_logs:
        if activity.created_at:
            activity_dates.append(
                activity.created_at
            )

    for scan in scans:
        if scan.created_at:
            activity_dates.append(
                scan.created_at
            )

    for report in scam_reports:
        if report.created_at:
            activity_dates.append(
                report.created_at
            )

    for job in saved_jobs:
        if job.created_at:
            activity_dates.append(
                job.created_at
            )

    for job in employer_jobs:
        if job.created_at:
            activity_dates.append(
                job.created_at
            )

    last_activity = (
        max(activity_dates)
        if activity_dates
        else None
    )

    # -----------------------------------------------------
    # COUNTS
    # -----------------------------------------------------

    total_scans = len(scans)

    total_scam_reports = len(
        scam_reports
    )

    total_saved_jobs = len(
        saved_jobs
    )

    total_employer_jobs = len(
        employer_jobs
    )

    total_activity = len(
        activity_logs
    )

    high_risk_scans = sum(
        1
        for scan in scans
        if scan.risk_score is not None
        and scan.risk_score >= 60
    )

    medium_risk_scans = sum(
        1
        for scan in scans
        if scan.risk_score is not None
        and 30 <= scan.risk_score < 60
    )

    low_risk_scans = sum(
        1
        for scan in scans
        if scan.risk_score is not None
        and scan.risk_score < 30
    )

    # -----------------------------------------------------
    # ADMIN USER DETAIL
    # -----------------------------------------------------

    return render_template(
        "admin_user_detail.html",

        user=user,

        scans=scans,

        scam_reports=scam_reports,

        saved_jobs=saved_jobs,

        employer_jobs=employer_jobs,

        activity_logs=activity_logs,

        last_activity=last_activity,

        total_scans=total_scans,

        total_scam_reports=total_scam_reports,

        total_saved_jobs=total_saved_jobs,

        total_employer_jobs=total_employer_jobs,

        total_activity=total_activity,

        high_risk_scans=high_risk_scans,

        medium_risk_scans=medium_risk_scans,

        low_risk_scans=low_risk_scans
    )