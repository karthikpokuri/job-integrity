import json

from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user

from database.database import db
from models.scan import Scan


reports_bp = Blueprint(
    "reports",
    __name__,
    url_prefix="/reports"
)


# --------------------------------
# REPORT HISTORY
# --------------------------------

@reports_bp.route("/")
@login_required
def reports():

    page = request.args.get(
        "page",
        1,
        type=int
    )

    per_page = 10

    pagination = (
        Scan.query
        .filter_by(
            user_id=current_user.id
        )
        .order_by(
            Scan.created_at.desc()
        )
        .paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )
    )

    scans = pagination.items

    # Convert stored JSON risk factors
    # into a Python list for the template.

    for scan in scans:

        try:

            scan.risk_factors_list = (
                json.loads(scan.risk_factors)
                if scan.risk_factors
                else []
            )

        except (
            json.JSONDecodeError,
            TypeError
        ):

            scan.risk_factors_list = []


    return render_template(
        "reports.html",
        scans=scans,
        pagination=pagination
    )


# --------------------------------
# REPORT DETAILS
# --------------------------------

@reports_bp.route("/<int:scan_id>")
@login_required
def report_detail(scan_id):

    scan = (
        Scan.query
        .filter_by(
            id=scan_id,
            user_id=current_user.id
        )
        .first_or_404()
    )

    try:

        scan.risk_factors_list = (
            json.loads(scan.risk_factors)
            if scan.risk_factors
            else []
        )

    except (
        json.JSONDecodeError,
        TypeError
    ):

        scan.risk_factors_list = []


    return render_template(
        "report_detail.html",
        scan=scan
    )


# --------------------------------
# DELETE REPORT
# --------------------------------

@reports_bp.route(
    "/delete/<int:scan_id>",
    methods=["POST"]
)
@login_required
def delete_report(scan_id):

    scan = (
        Scan.query
        .filter_by(
            id=scan_id,
            user_id=current_user.id
        )
        .first_or_404()
    )


    db.session.delete(scan)

    db.session.commit()


    flash(
        "Analysis report deleted successfully.",
        "success"
    )


    return redirect(
        url_for("reports.reports")
    )