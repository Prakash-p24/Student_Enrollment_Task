from marshmallow import Schema, fields

class CourseSchema(Schema):  
    course_name = fields.String(required=True)
    start_date = fields.Date(required=True) 
    end_date = fields.Date(allow_none=True) 
    

course_schema = CourseSchema()


class EnrollmentSchema(Schema):
    start_time = fields.Time(required=True)
    end_time = fields.Time(required=True) 

enrollment_schema = EnrollmentSchema()
