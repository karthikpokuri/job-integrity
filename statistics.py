import json

from flask import Blueprint, render_template
from flask_login import login_required, current_user

from models.scan import Scan


statistics_bp = Blueprint(
    "statistics",
    __name__,
    url_prefix="/statistics"
)


@statistics_bp.route("/")
@login_required
def statistics():

    scans = (
        Scan.query
        .filter_by(user_id=current_user.id)
        .order_by(Scan.created_at.asc())
        .all()
    )

    total_checks = len(scans)

    high_risk = 0
    medium_risk = 0
    low_risk = 0

    total_score = 0

    scan_scores = []

    for index, scan in enumerate(scans, start=1):

        score = int(scan.risk_score or 0)

        total_score += score

        risk_level = (
            scan.risk_level
            or "Low Risk"
        )

        if risk_level == "High Risk":

            high_risk += 1

        elif risk_level == "Medium Risk":

            medium_risk += 1

        else:

            low_risk += 1

        scan_scores.append(
            {
                "scan": f"Scan {index}",
                "score": score
            }
        )


    # -----------------------------
    # AVERAGE RISK
    # -----------------------------

    if total_checks > 0:

        average_risk = round(
            total_score / total_checks
        )

    else:

        average_risk = 0


    # -----------------------------
    # RISK DISTRIBUTION
    # -----------------------------

    risk_distribution = {

        "High Risk": high_risk,

        "Medium Risk": medium_risk,

        "Low Risk": low_risk

    }


    # -----------------------------
    # RISK COUNTS
    # -----------------------------

    risk_counts = [

        {
            "level": "High Risk",
            "count": high_risk
        },

        {
            "level": "Medium Risk",
            "count": medium_risk
        },

        {
            "level": "Low Risk",
            "count": low_risk
        }

    ]


    return render_template(

        "statistics.html",

        total_checks=total_checks,

        high_risk=high_risk,

        medium_risk=medium_risk,

        low_risk=low_risk,

        average_risk=average_risk,

        risk_distribution=risk_distribution,

        risk_counts=risk_counts,

        scan_scores=scan_scores

    )