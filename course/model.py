import uuid
from sqlalchemy import Uuid
from datetime import datetime
from extensions import db

class Course(db.Model):

    __tablename__ = 'course'

    id = db.Column(Uuid, primary_key=True, default=uuid.uuid4)
    course_name = db.Column(db.String(80), nullable=False)
    start_date = db.Column(db.Date, nullable=True)
    end_date = db.Column(db.Date, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    is_active = db.Column(db.Boolean, default=True) 

    staff_course = db.relationship('StaffAvailability', backref='course', lazy='dynamic') 

    def __repr__(self):
        return f'<course {self.course_name}>'
    

class Enrollment(db.Model):

    __tablename__ = 'enrollment'

    id = db.Column(Uuid, primary_key=True, default=uuid.uuid4)
    start_time = db.Column(db.Time, nullable=False) 
    end_time = db.Column(db.Time, nullable=True)
    student_id = db.Column(Uuid, db.ForeignKey('student.id'), nullable=False)
    staff_availability_id = db.Column(Uuid, db.ForeignKey('staff_availability.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    is_active = db.Column(db.Boolean, default=True) 
    
