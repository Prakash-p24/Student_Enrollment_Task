from flask import  jsonify, request
from .model import Staff,StaffAvailability
from extensions import db
from marshmallow import ValidationError
from .validations import staff_schema,staff_availability_schema
from datetime import time

def get_staffs():
    staffs = Staff.query.filter_by(is_active=True).all()

    if staffs:
        return jsonify({
                    "staffs": [
                        {
                            "Properties": {
                                "name": f"{staff.first_name} {staff.last_name}",
                                "email": staff.email,
                                "phone_number": staff.phone_number
                            }
                        }
                        for staff in staffs
                    ],
                    "Status Code": 200
                })
    else:
        return jsonify({"message": "Staffs not found"}), 200
    
def add_staffs():
    json_data = request.get_json()
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400

    try:
        staff_data = {
            "first_name": json_data.get("first_name"),
            "last_name": json_data.get("last_name"),
            "email": json_data.get("email"),
            "phone_number": json_data.get("phone_number")
        }
        data_dict = staff_schema.load(staff_data)
        print(data_dict)

        staff_course = json_data.get("course_id")
        staff_starttime = json_data.get("start_time")
        staff_endtime = json_data.get("end_time")
        print(staff_endtime)

        existing_staff = Staff.query.filter(Staff.email == data_dict["email"]).first()
        print(existing_staff)

        if not existing_staff:
            staff = Staff(**data_dict)
            db.session.add(staff)
            db.session.commit()
            print("hi")
            avail_data = {
                "staff_id": staff.id,
                "course_id": staff_course,
                "start_time": staff_starttime,
                "end_time": staff_endtime
            }
            avail = staff_availability_schema.load(avail_data)
            staff_avail = StaffAvailability(**avail,reason = "active")
            db.session.add(staff_avail)
            db.session.commit()

            return jsonify({"message": "New staff added successfully"}), 201

        else:
            print("di")
            avail_data = {
                "staff_id": existing_staff.id,
                "course_id": staff_course,
                "start_time": staff_starttime,
                "end_time": staff_endtime
            }
            avail = staff_availability_schema.load(avail_data)
            repeated_staff = StaffAvailability.query.filter(StaffAvailability.course_id == avail_data["course_id"], StaffAvailability.staff_id == avail_data["staff_id"]).first()
            if repeated_staff:
                return jsonify({
                "message": "Please make correct course,You already enrolled"})

            else:
                staff_avail = StaffAvailability(**avail,reason = "active")
                db.session.add(staff_avail)
                db.session.commit()

                return jsonify({
                    "Status Code":201,
                    "message": "Staff availability added successfully",
                    "Properties":{
                    "staff_id": staff_avail.staff_id,
                    "course_id": staff_avail.course_id,
                    "start_time": staff_avail.start_time.strftime("%H:%M:%S"),
                    "end_time": staff_avail.end_time.strftime("%H:%M:%S"),
                }})

    except ValidationError as err:
        return jsonify({"errors": err.messages}), 400
    

def update_staffs(course_id):
    json_data = request.get_json()
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400
    
    staff = Staff.query.get(course_id)
    if not staff:
        return jsonify({"message": "Staff not found"}), 404

    try:
    
        data_dict = staff_schema.load(json_data, partial=True)

        for key, value in data_dict.items():
            setattr(staff, key, value)

        db.session.commit()
        return jsonify({"Status Code":200,"message": "Staff updated","Properties":{ "Updated details": staff_schema.dump(staff)}})

    except ValidationError as err:
        return jsonify(err.messages), 400


def delete_staffs(course_id):

    staff = Staff.query.get(course_id)
    if not staff:
        return jsonify({"message": "Course not found"}), 404

    if not staff.is_active:
        return jsonify({"message": "Course already deleted"}), 400

    staff.is_active = False
    db.session.commit()

    return jsonify({"message": "Course  deleted Successfully"}), 200


def relieve():
    json_data = request.get_json()
    id = json_data.get("staff_id")
    reason = json_data.get("reason")
    start = time.fromisoformat(json_data.get("start_time"))
    end = time.fromisoformat(json_data.get("end_time"))
    staff_leave = StaffAvailability.query.filter_by(staff_id = id,start_time = start, end_time = end).first()
    if not staff_leave:
        return jsonify({"message": "Please enter correct credentials"}), 404
    
    if not staff_leave.is_active:
        return jsonify({"message": "You Already Cancelled"}), 400
    
    staff_leave.is_active = False
    staff_leave.reason = reason
    db.session.commit()

    return jsonify({"message": "Cancelled Successfully"}), 200