from flask import Flask
from extensions import db, migrate
from student.api import api_bp
from staff.api import staff__bp
from course.api import course__bp

def create_app():
    app = Flask(__name__)

    # Database config
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:35@localhost:5432/enroll'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)

 
    from student.model import Student
    from staff.model import Staff, StaffAvailability
    from course.model import Course, Enrollment

    # Register blueprints
    app.register_blueprint(api_bp)
    app.register_blueprint(staff__bp)
    app.register_blueprint(course__bp)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
