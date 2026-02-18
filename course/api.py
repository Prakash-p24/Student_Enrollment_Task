from flask import Blueprint
from .service import get_course,add_courses,update_courses,fullupdate_courses,delete_courses

course__bp = Blueprint('course', __name__, url_prefix='/course')

@course__bp.route('/courses', methods=['GET'])
def get_courses():
    return get_course()
    


@course__bp.route('/create', methods=['POST'])
def add_course():
    return add_courses()


@course__bp.route('/update/<uuid:course_id>', methods=['PATCH'])
def update_course(course_id):
    return update_courses(course_id)
   

@course__bp.route('/change/<uuid:course_id>', methods=['PUT'])
def fullupdate_course(course_id):
    return fullupdate_courses(course_id)


@course__bp.route('/delete/<uuid:course_id>', methods=['DELETE'])
def delete_course(course_id):
    return delete_courses(course_id)



    
