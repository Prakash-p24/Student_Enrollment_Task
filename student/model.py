import uuid
from sqlalchemy import Uuid
from datetime import datetime
from extensions import db

class Student(db.Model):

    __tablename__ = 'student'

    id = db.Column(Uuid, primary_key=True, default=uuid.uuid4)
    first_name = db.Column(db.String(80), nullable=False)
    last_name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone_number = db.Column(db.String(20), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    is_active = db.Column(db.Boolean, default=True) 

    student_enroll = db.relationship('Enrollment', backref='student', lazy='dynamic')


    def __repr__(self):
        return '<Student %r>' % self.first_name
    
    