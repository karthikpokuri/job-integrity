import os

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)

from authlib.integrations.flask_client import OAuth

from database.database import db
from models.user import User
from models.activity_log import ActivityLog


auth_bp = Blueprint("auth", __name__)

oauth = OAuth()


# =========================================================
# OAUTH INITIALIZATION
# =========================================================

def init_oauth(app):

    oauth.init_app(app)

    if (
        os.getenv("GOOGLE_CLIENT_ID")
        and os.getenv("GOOGLE_CLIENT_SECRET")
    ):
        oauth.register(
            name="google",
            client_id=os.getenv("GOOGLE_CLIENT_ID"),
            client_secret=os.getenv("GOOGLE_CLIENT_SECRET"),
            server_metadata_url=(
                "https://accounts.google.com/"
                ".well-known/openid-configuration"
            ),
            client_kwargs={
                "scope": "openid email profile"
            }
        )


# =========================================================
# SOCIAL USER
# =========================================================

def find_or_create_social_user(email, name):

    if not email:
        return None

    email = email.strip().lower()

    user = User.query.filter_by(
        email=email
    ).first()

    if user:
        return user

    user = User(
        name=name or "Job Integrity User",
        email=email,
        role="job_seeker"
    )
    

    user.set_password(
        os.urandom(32).hex()
    )

    db.session.add(user)
    db.session.commit()

    return user


# =========================================================
# NORMAL LOGIN
# =========================================================

@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        remember = (
            request.form.get("remember") == "on"
        )

        if not email:
            flash(
                "Please enter your email address.",
                "error"
            )
            return render_template("login.html")

        if not password:
            flash(
                "Please enter your password.",
                "error"
            )
            return render_template("login.html")

        user = User.query.filter_by(
            email=email
        ).first()

        if user and user.check_password(password):

            login_user(
                user,
                remember=remember
            )

            # Activity tracking
            db.session.add(
                ActivityLog(
                    user_id=user.id,
                    action="Login",
                    details="Local login"
                )
            )

            db.session.commit()

            # Admin
            if user.role == "admin":
                return redirect(
                    url_for("admin.admin_dashboard")
                )

            # Employer
            if user.role == "employer":
                return redirect(
                    url_for("employer.employer")
                )

            # Normal user
            return redirect(
                url_for("dashboard.dashboard")
            )

        flash(
            "Invalid email or password.",
            "error"
        )

    return render_template(
        "login.html"
    )


# =========================================================
# REGISTER
# =========================================================

@auth_bp.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        name = request.form.get(
            "name",
            ""
        ).strip()

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        confirm_password = request.form.get(
            "confirm_password",
            ""
        )

        if not name or not email or not password:
            flash(
                "Please fill in all required fields.",
                "error"
            )
            return render_template(
                "register.html"
            )

        if password != confirm_password:
            flash(
                "Passwords do not match.",
                "error"
            )
            return render_template(
                "register.html"
            )

        if len(password) < 8:
            flash(
                "Password must contain at least 8 characters.",
                "error"
            )
            return render_template(
                "register.html"
            )

        existing_user = User.query.filter_by(
            email=email
        ).first()

        if existing_user:
            flash(
                "An account with this email already exists.",
                "error"
            )
            return render_template(
                "register.html"
            )

        # Public registration = job seeker only
        user = User(
            name=name,
            email=email,
            role="job_seeker"
        )
        user.job_integrity_id = User.generate_job_integrity_id()

        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        login_user(user)

        # Activity tracking
        db.session.add(
            ActivityLog(
                user_id=user.id,
                action="Login",
                details="Registration login"
            )
        )

        db.session.commit()

        flash(
            "Account created successfully.",
            "success"
        )

        return redirect(
            url_for("dashboard.dashboard")
        )

    return render_template(
        "register.html"
    )


# =========================================================
# GOOGLE LOGIN
# =========================================================

@auth_bp.route("/auth/google")
def google_login():

    if not getattr(oauth, "google", None):
        flash(
            "Google login is not configured yet.",
            "error"
        )
        return redirect(
            url_for("auth.login")
        )

    redirect_uri = url_for(
        "auth.google_callback",
        _external=True
    )

    return oauth.google.authorize_redirect(
        redirect_uri
    )


@auth_bp.route("/auth/google/callback")
def google_callback():

    try:

        token = oauth.google.authorize_access_token()

        userinfo = token.get("userinfo")

        if not userinfo:
            flash(
                "Google account information was not received.",
                "error"
            )
            return redirect(
                url_for("auth.login")
            )

        user = find_or_create_social_user(
            userinfo.get("email"),
            userinfo.get("name")
        )

        if not user:
            flash(
                "Google account does not provide a usable email.",
                "error"
            )
            return redirect(
                url_for("auth.login")
            )

        login_user(user)

        # Activity tracking
        db.session.add(
            ActivityLog(
                user_id=user.id,
                action="Login",
                details="Google login"
            )
        )

        db.session.commit()

        if user.role == "admin":
            return redirect(
                url_for("admin.admin_dashboard")
            )

        return redirect(
            url_for("dashboard.dashboard")
        )

    except Exception as error:

        print(
            "Google OAuth Error:",
            error
        )

        flash(
            "Google login could not be completed.",
            "error"
        )

        return redirect(
            url_for("auth.login")
        )


# =========================================================
# FACEBOOK LOGIN
# =========================================================

@auth_bp.route("/auth/facebook")
def facebook_login():

    if not getattr(oauth, "facebook", None):
        flash(
            "Facebook login is not configured yet.",
            "error"
        )
        return redirect(
            url_for("auth.login")
        )

    redirect_uri = url_for(
        "auth.facebook_callback",
        _external=True
    )

    return oauth.facebook.authorize_redirect(
        redirect_uri
    )


@auth_bp.route("/auth/facebook/callback")
def facebook_callback():

    try:

        token = oauth.facebook.authorize_access_token()

        response = oauth.facebook.get(
            "me",
            params={
                "fields": "id,name,email"
            }
        )

        profile = response.json()

        user = find_or_create_social_user(
            profile.get("email"),
            profile.get("name")
        )

        if not user:
            flash(
                "Facebook did not provide a usable email.",
                "error"
            )
            return redirect(
                url_for("auth.login")
            )

        login_user(user)

        db.session.add(
            ActivityLog(
                user_id=user.id,
                action="Login",
                details="Facebook login"
            )
        )

        db.session.commit()

        if user.role == "admin":
            return redirect(
                url_for("admin.admin_dashboard")
            )

        return redirect(
            url_for("dashboard.dashboard")
        )

    except Exception as error:

        print(
            "Facebook OAuth Error:",
            error
        )

        flash(
            "Facebook login could not be completed.",
            "error"
        )

        return redirect(
            url_for("auth.login")
        )


# =========================================================
# LINKEDIN LOGIN
# =========================================================

@auth_bp.route("/auth/linkedin")
def linkedin_login():

    if not getattr(oauth, "linkedin", None):
        flash(
            "LinkedIn login is not configured yet.",
            "error"
        )
        return redirect(
            url_for("auth.login")
        )

    redirect_uri = url_for(
        "auth.linkedin_callback",
        _external=True
    )

    return oauth.linkedin.authorize_redirect(
        redirect_uri
    )


@auth_bp.route("/auth/linkedin/callback")
def linkedin_callback():

    try:

        token = oauth.linkedin.authorize_access_token()

        userinfo = token.get("userinfo")

        if not userinfo:
            flash(
                "LinkedIn account information was not received.",
                "error"
            )
            return redirect(
                url_for("auth.login")
            )

        user = find_or_create_social_user(
            userinfo.get("email"),
            userinfo.get("name")
        )

        if not user:
            flash(
                "LinkedIn account does not provide a usable email.",
                "error"
            )
            return redirect(
                url_for("auth.login")
            )

        login_user(user)

        db.session.add(
            ActivityLog(
                user_id=user.id,
                action="Login",
                details="LinkedIn login"
            )
        )

        db.session.commit()

        if user.role == "admin":
            return redirect(
                url_for("admin.admin_dashboard")
            )

        return redirect(
            url_for("dashboard.dashboard")
        )

    except Exception as error:

        print(
            "LinkedIn OAuth Error:",
            error
        )

        flash(
            "LinkedIn login could not be completed.",
            "error"
        )

        return redirect(
            url_for("auth.login")
        )


# =========================================================
# LOGOUT
# =========================================================

@auth_bp.route("/logout")
@login_required
def logout():

    user_id = current_user.id

    db.session.add(
        ActivityLog(
            user_id=user_id,
            action="Logout",
            details="User logout"
        )
    )

    db.session.commit()

    logout_user()

    flash(
        "You have been logged out successfully.",
        "success"
    )

    return redirect(
        url_for("auth.login")
    )