from flask import Blueprint, render_template, request, flash
from flask_login import login_required, current_user

from urllib.parse import urlparse

from database.database import db
from models.scan import Scan

from services.detection_engine import analyze_job
from services.url_checker import fetch_job_page

import json


scanner_bp = Blueprint(
    "scanner",
    __name__,
    url_prefix="/scanner"
)


@scanner_bp.route("/", methods=["GET", "POST"])
@login_required
def scanner():

    job_title = ""
    company_name = ""
    job_text = ""
    job_url = ""

    result = None

    if request.method == "POST":

        # --------------------------------
        # GET FORM DATA
        # --------------------------------

        job_title = request.form.get(
            "job_title",
            ""
        ).strip()

        company_name = request.form.get(
            "company_name",
            ""
        ).strip()

        job_text = request.form.get(
            "job_text",
            ""
        ).strip()

        job_url = request.form.get(
            "job_url",
            ""
        ).strip()


        # --------------------------------
        # BASIC VALIDATION
        # --------------------------------

        if not job_title:

            flash(
                "Please enter the job title.",
                "error"
            )

            return render_template(
                "scanner.html",
                job_title=job_title,
                company_name=company_name,
                job_text=job_text,
                job_url=job_url,
                result=None
            )


        if not job_text and not job_url:

            flash(
                "Please enter a job description or job URL.",
                "error"
            )

            return render_template(
                "scanner.html",
                job_title=job_title,
                company_name=company_name,
                job_text=job_text,
                job_url=job_url,
                result=None
            )


        # --------------------------------
        # URL VALIDATION
        # --------------------------------

        if job_url:

            parsed_url = urlparse(
                job_url
            )

            if (
                parsed_url.scheme
                not in ["http", "https"]
                or not parsed_url.netloc
            ):

                flash(
                    "Please enter a valid URL starting with http:// or https://",
                    "error"
                )

                return render_template(
                    "scanner.html",
                    job_title=job_title,
                    company_name=company_name,
                    job_text=job_text,
                    job_url=job_url,
                    result=None
                )


        # --------------------------------
        # PREPARE ANALYSIS TEXT
        # --------------------------------

        analysis_parts = []


        if job_title:

            analysis_parts.append(
                "Job Title: " + job_title
            )


        if company_name:

            analysis_parts.append(
                "Company Name: " + company_name
            )


        if job_text:

            analysis_parts.append(
                "\nJob Description:\n" + job_text
            )


        # --------------------------------
        # FETCH JOB WEBPAGE
        # --------------------------------

        page_fetch_failed = False

        if job_url:

            page_result = fetch_job_page(
                job_url
            )


            if page_result["success"]:

                analysis_parts.append(
                    "\nJob URL:\n"
                    + job_url
                    + "\n\nJob Page Content:\n"
                    + page_result["text"]
                )

            else:

                page_fetch_failed = True

                flash(
                    "The job webpage could not be fetched. "
                    "The pasted job description will still be analyzed.",
                    "error"
                )


        # --------------------------------
        # COMBINE ANALYSIS CONTENT
        # --------------------------------

        analysis_text = "\n".join(
            analysis_parts
        ).strip()


        # --------------------------------
        # RUN DETECTION
        # --------------------------------

        if analysis_text:

            result = analyze_job(
                analysis_text
            )


            # --------------------------------
            # SAVE SCAN HISTORY
            # --------------------------------

            scan = Scan(

                user_id=current_user.id,

                job_text=analysis_text,

                risk_score=result["risk_score"],

                risk_level=result["risk_level"],

                risk_factors=json.dumps(
                    result["risk_factors"]
                )
            )


            db.session.add(
                scan
            )

            db.session.commit()


    # --------------------------------
    # RENDER SCANNER
    # --------------------------------

    return render_template(

        "scanner.html",

        job_title=job_title,

        company_name=company_name,

        job_text=job_text,

        job_url=job_url,

        result=result
    )