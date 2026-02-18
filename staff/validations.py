from marshmallow import Schema, fields, validate

class StaffSchema(Schema):  
    first_name = fields.String(required=True)
    last_name = fields.String(required=True)
    email = fields.Email(required=True)
    phone_number = fields.Str(required=True, validate=validate.Regexp(r'^\+?1?\d{9,15}$'))


staff_schema = StaffSchema()

class StaffAvailabilitySchema(Schema):
    start_time = fields.Time(required=True)
    end_time = fields.Time(required=True)
    staff_id = fields.UUID(required=True)
    course_id = fields.UUID(required=True)

staff_availability_schema = StaffAvailabilitySchema()