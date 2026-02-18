from flask import Blueprint
from .service import get_students,add_students,update_students,delete_students,student_courses 
api_bp = Blueprint('student', __name__, url_prefix='/student')

@api_bp.route('/list', methods=['GET'])
def get_student():
    return get_students()



@api_bp.route('/add', methods=['POST'])
def add_student():
    return add_students()



@api_bp.route('/update/<uuid:id>', methods=['PATCH'])
def update_student(id):
    return update_students(id)



@api_bp.route('/delete/<uuid:id>', methods=['DELETE'])
def delete_student(id):
    return delete_students(id)

@api_bp.route('/course/<uuid:id>', methods=['GET'])
def student_course(id):
    return student_courses(id)



