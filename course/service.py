from flask import  jsonify, request
from .model import Course
from extensions import db
from marshmallow import ValidationError
from .validations import course_schema
from datetime import date,datetime
import datetime

def get_course():
    courses = Course.query.filter_by(is_active=True).all()
    if courses:
        return jsonify ({"Status Code": 200,
                    "Courses": [
                        {
                            "Properties": {
                                "name": course.course_name,
                                "start_date":course.start_date,
                                "end_date":course.end_date
                            }
                        }
                        for course in courses
                    ]                   
                })
    else:
        return jsonify({"message": "Course not found"}), 200



def add_courses():
    json_data = request.get_json()
    start = json_data.get("start_date")
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400
    
    datetime_object = datetime.datetime.strptime(start, '%Y-%m-%d')
    date_only_object = datetime_object.date()
    today = date.today()
    if date_only_object < today:
        return jsonify({"message": "Enter valid date"}), 400
    
    try:
        data_dict = course_schema.load(json_data)
        existing_course = Course.query.filter(
        db.func.lower(Course.course_name) == data_dict["course_name"].lower()
          ).first()

        if existing_course:
            return jsonify({"message": "Course already exists"}), 409 
        else:
            course = Course(**data_dict) 
            db.session.add(course)
            db.session.commit()

            return jsonify({"Status Code":201,'message': 'Course added successfully', "Properties":{'id': course.id, 'course_name':course.course_name,'start_date':course.start_date}})
    except ValidationError as err:
        return jsonify(err.messages), 400


def update_courses(course_id):
    json_data = request.get_json()
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400
    
    course = Course.query.get(course_id)
    if not course:
        return jsonify({"message": "Course not found"}), 404

    try:
    
        data_dict = course_schema.load(json_data, partial=True)

        for key, value in data_dict.items():
            setattr(course, key, value)

        db.session.commit()
        return jsonify({"Status Code":200,"message": "Course updated","Properties":{ "course": course_schema.dump(course)}})

    except ValidationError as err:
        return jsonify(err.messages), 400
    

def fullupdate_courses(course_id):
    json_data = request.get_json()
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400
    
    course = Course.query.get(course_id)
    if not course:
        return jsonify({"message": "Course not found"}), 404

    try:
    
        data_dict = course_schema.load(json_data)

        for key, value in data_dict.items():
            setattr(course, key, value)

        db.session.commit()
        return jsonify({"Status Code":200,"message": "Course updated", "Properties":{"course": course_schema.dump(course)}})

    except ValidationError as err:
        return jsonify(err.messages), 400
    

def delete_courses(course_id):

    course = Course.query.get(course_id)
    if not course:
        return jsonify({"message": "Course not found"}), 404

    if not course.is_active:
        return jsonify({"message": "Course already deleted"}), 400

    course.is_active = False
    db.session.commit()

    return jsonify({"message": "Course  deleted Successfully"}), 200

