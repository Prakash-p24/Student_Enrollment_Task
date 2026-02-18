from flask import  jsonify, request
from .model import Student
from course.model import Course
from course.model import Enrollment
from extensions import db
from marshmallow import ValidationError
from .validations import student_schema
from course.validations import enrollment_schema
from datetime import time,datetime,date
import datetime
from staff.model import StaffAvailability,Staff
def get_students():
    students = Student.query.filter_by(is_active=True).all()
    if students:
        return jsonify({
                    "students": [
                        {
                            "Properties": {
                                "name": f"{student.first_name} {student.last_name}",
                                "email": student.email,
                                "phone_number": student.phone_number
                            }
                        }
                        for student in students
                    ],
                    "Status Code": 200
                })


    else:
        return jsonify({"message": "No Students actively enrolled"}),200


def add_students():
    json_data = request.get_json()
    date_valid = json_data.get("date")
    datetime_object = datetime.datetime.strptime(date_valid, '%Y-%m-%d')
    date_only_object = datetime_object.date()
    course = json_data.get("course_id")
    course_date = Course.query.get(course)
    course_datee = course_date.start_date
    
    if date_only_object < course_datee:
        return jsonify({"message": "No Course Available in this date"}), 400
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400

    try:
    
        student_data = {
            "first_name": json_data.get("first_name"),
            "last_name": json_data.get("last_name"),
            "email": json_data.get("email"),
            "phone_number": json_data.get("phone_number")
        }
        data_dict = student_schema.load(student_data)
        print(data_dict)

        try:
            student_starttime = time.fromisoformat(json_data.get("start_time"))
            student_endtime = time.fromisoformat(json_data.get("end_time"))
            course = json_data.get("course_id")
            print(student_endtime)
        except :
            return jsonify({"message": "Invalid time format. Use HH:MM"}), 400
        

        staff_availability = StaffAvailability.query.filter(StaffAvailability.start_time <= student_starttime,
                                                            StaffAvailability.end_time>=student_endtime,StaffAvailability.course_id == course).first()
        print(staff_availability)
        
        
        if staff_availability is None:
                   return jsonify({"message": "No Course found this time"}),200

        staff_availability_id = staff_availability.id
        

        existing_student = Student.query.filter_by(email=data_dict["email"]).first()

        if not existing_student:
            student = Student(**data_dict)
            db.session.add(student)
            db.session.commit()

            avail_data = {
                        "start_time": student_starttime,
                        "end_time": student_endtime
                    }


            enroll = enrollment_schema.load(avail_data)
            student_enroll = Enrollment(
                    **enroll,
                    staff_availability_id=staff_availability_id,
                    student_id=student.id
                )
            db.session.add(student_enroll)
            db.session.commit()

            return jsonify({"message": "Enrollment successfully"}), 201

        else:
            
            repeated_enrollment = Enrollment.query.filter_by(
                student_id=existing_student.id,
                staff_availability_id=staff_availability_id
            ).first()
            
            if repeated_enrollment:
                return jsonify({"message": "You already enrolled  this Course"}),200

            avail_data = {
                "start_time": student_starttime,
                "end_time": student_endtime
            }
            
            enroll = enrollment_schema.load(avail_data)
            print("hi")
            student_enroll = Enrollment(**enroll,staff_availability_id=staff_availability_id,
                    student_id=existing_student.id)
            db.session.add(student_enroll)
            db.session.commit()

            return jsonify({"message": "Enrollment added Successfully"}), 201

    except Exception as e:
        return jsonify({"message": "An error occurred", "error": str(e)}), 500
    


def update_students(id):
    json_data = request.get_json()
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400
    
    student = Student.query.get(id)
    if not student:
        return jsonify({"message": "Student not found"}), 404

    try:
    
        data_dict = student_schema.load(json_data, partial=True)

        for key, value in data_dict.items():
            setattr(student, key, value)

        db.session.commit()
        return jsonify({"Status Code": 200,"message": "Student updated","Properties":{ "Updated details": student_schema.dump(student)}}), 200

    except ValidationError as err:
        return jsonify(err.messages), 400
    


def delete_students(id):

    student = Student.query.get(id)
    if not student:
        return jsonify({"message": "Student not found"}), 404

    if not student.is_active:
        return jsonify({"message": "Course already deleted"}), 400

    student.is_active = False
    db.session.commit()

    return jsonify({"message": "Course  deleted Successfully"}), 200


def student_courses(id):
    enrollments = Enrollment.query.filter_by(student_id=id).all()
    data_list = []

    for student_course in enrollments:
        staff_avail = student_course.staff_availability.staff_id
        course_avail = student_course.staff_availability.course_id

        staff = Staff.query.get(staff_avail)
        course = Course.query.get(course_avail)

        data_list.append({
            "Student Name": student_course.student.first_name,
            "Start time": str(student_course.start_time),
            "End Time": str(student_course.end_time),
            "Staff": staff.first_name ,
            "Course": course.course_name 
        })

    # return jsonify([
    #                 {
    #                     "Properties": {
    #                         "Enrollment": data
    #                     }
    #                 }
    #                for data in data_list]
    #             )

    return jsonify(
                    {
                         "Properties": {
                             "Enrollment": data_list
                         }
                     }
                    
                 )
    
