from app import app
from database.database import db
from models.user import User


with app.app_context():

    # Only this account should remain admin
    admin = User.query.filter_by(
        email="admin@gmail.com"
    ).first()

    if admin:
        admin.role = "admin"

    # Change every other admin account to job_seeker
    other_admins = User.query.filter(
        User.role == "admin",
        User.email != "admin@gmail.com"
    ).all()

    for user in other_admins:
        user.role = "job_seeker"

    db.session.commit()

    print("====================================")
    print("ADMIN ROLES FIXED")
    print("====================================")
    print("Official Admin : admin@gmail.com")
    print("Other admins changed to: job_seeker")
    print("====================================")

    print("\nCurrent admin accounts:")

    admins = User.query.filter_by(
        role="admin"
    ).all()

    for user in admins:
        print(
            f"- {user.name} | {user.email} | {user.role}"
        )