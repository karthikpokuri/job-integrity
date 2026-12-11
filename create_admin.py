from app import app
from database.database import db
from models.user import User


ADMIN_EMAIL = "admin@gmail.com"
ADMIN_PASSWORD = "Admin@12345"
ADMIN_NAME = "Job Integrity Admin"


with app.app_context():

    existing_user = User.query.filter_by(
        email=ADMIN_EMAIL
    ).first()

    if existing_user:

        existing_user.role = "admin"
        existing_user.name = ADMIN_NAME
        existing_user.set_password(ADMIN_PASSWORD)

        db.session.commit()

        print("====================================")
        print("ADMIN ACCOUNT UPDATED")
        print("====================================")
        print("Email    :", ADMIN_EMAIL)
        print("Password :", ADMIN_PASSWORD)
        print("Role     :", existing_user.role)
        print("====================================")

    else:

        admin = User(
            name=ADMIN_NAME,
            email=ADMIN_EMAIL,
            role="admin"
        )

        admin.set_password(ADMIN_PASSWORD)

        db.session.add(admin)
        db.session.commit()

        print("====================================")
        print("ADMIN ACCOUNT CREATED")
        print("====================================")
        print("Email    :", ADMIN_EMAIL)
        print("Password :", ADMIN_PASSWORD)
        print("Role     :", admin.role)
        print("====================================")