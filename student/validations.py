from marshmallow import Schema, fields, validate

class StudentSchema(Schema):  
    first_name = fields.String(required=True)
    last_name = fields.String(required=True)  
    email = fields.Email(required=True)
    phone_number = fields.Str(required=True, validate=validate.Regexp(r'^\+?1?\d{9,15}$'))


student_schema = StudentSchema()  

