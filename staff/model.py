import uuid
from sqlalchemy import Uuid
from datetime import datetime
from extensions import db

class Staff(db.Model):

    __tablename__ = 'staff'

    id = db.Column(Uuid, primary_key=True, default=uuid.uuid4)
    first_name = db.Column(db.String(80), nullable=False)
    last_name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone_number = db.Column(db.String(20), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    is_active = db.Column(db.Boolean, default=True) 

    staff_availability = db.relationship('StaffAvailability', backref='staff', lazy='dynamic')


    def __repr__(self):
        return f'<User {self.first_name}>'
    

class StaffAvailability(db.Model):

    __tablename__ = 'staff_availability'
  
    id = db.Column(Uuid, primary_key=True, default=uuid.uuid4)
    start_time = db.Column(db.Time, nullable=False) 
    end_time = db.Column(db.Time, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    staff_id = db.Column(Uuid, db.ForeignKey('staff.id'), nullable=False)
    course_id = db.Column(Uuid, db.ForeignKey('course.id'), nullable=False)
    reason = db.Column(db.Text, default='active') 

    staff_availability_enroll = db.relationship('Enrollment', backref='staff_availability', lazy='dynamic')









   
