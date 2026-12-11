from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from database.database import db

settings_bp = Blueprint("settings", __name__, url_prefix="/settings")


@settings_bp.route("/", methods=["GET", "POST"])
@login_required
def settings():

    # Update settings from toggle buttons
    if request.method == "POST":

        data = request.get_json(silent=True) or {}

        setting = data.get("setting")
        value = data.get("value")

        allowed_settings = {
            "safety_alerts",
            "analysis_updates"
        }

        if setting not in allowed_settings:
            return jsonify({
                "success": False,
                "error": "Invalid setting"
            }), 400

        setattr(current_user, setting, bool(value))

        db.session.commit()

        return jsonify({
            "success": True,
            "setting": setting,
            "value": getattr(current_user, setting)
        })

    return render_template("settings.html")