import os
import logging

from flask import Flask
from werkzeug.middleware.proxy_fix import ProxyFix

from config import Config
from database.database import db

from flask_login import LoginManager


def create_app():

    app = Flask(__name__)

    # Render sits behind a proxy: this makes url_for(..., _external=True)
    # produce https:// links, which Google sign-in needs.
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

    app.config.from_object(Config)

    db.init_app(app)

    login_manager = LoginManager()

    login_manager.login_view = "auth.login"

    login_manager.init_app(app)

    from models.user import User
    from models.scan import Scan
    from models.report import ScamReport
    from models.saved_job import SavedJob
    from models.employer_job import EmployerJob

    @login_manager.user_loader
    def load_user(user_id):

        return db.session.get(
            User,
            int(user_id)
        )

    with app.app_context():
        try:
            db.create_all()
        except Exception as exc:
            # Don't crash the whole site if the database is unreachable;
            # the error shows in Render's Logs tab instead.
            logging.exception("Database setup failed: %s", exc)

    @app.route("/healthz")
    def healthz():
        return "ok", 200

    from routes.dashboard import dashboard_bp
    from routes.auth import auth_bp, init_oauth
    from routes.scanner import scanner_bp
    from routes.reports import reports_bp
    from routes.profile import profile_bp
    from routes.settings import settings_bp
    from routes.ai_assistant import ai_assistant_bp
    from routes.statistics import statistics_bp
    from routes.safety_center import safety_center_bp
    from routes.report_scam import report_scam_bp
    from routes.my_scam_reports import my_scam_reports_bp
    from routes.admin import admin_bp
    from routes.saved_jobs import saved_jobs_bp
    from routes.employer import employer_bp
    from models.activity_log import ActivityLog
    

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(scanner_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(settings_bp)
    app.register_blueprint(ai_assistant_bp)
    app.register_blueprint(statistics_bp)
    app.register_blueprint(safety_center_bp)
    app.register_blueprint(report_scam_bp)
    app.register_blueprint(my_scam_reports_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(saved_jobs_bp)
    app.register_blueprint(employer_bp)

    init_oauth(app)

    return app


app = create_app()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)