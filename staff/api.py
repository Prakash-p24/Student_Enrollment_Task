from flask import Blueprint
from .service import get_staffs,add_staffs,update_staffs,delete_staffs,relieve


staff__bp = Blueprint('staff', __name__, url_prefix='/staff')

@staff__bp.route('/staffs', methods=['GET'])
def get_staff():
    return get_staffs()


@staff__bp.route('/create', methods=['POST'])
def add_staff():
    return add_staffs()

@staff__bp.route('/update/<uuid:course_id>', methods=['PATCH'])
def update_staff(course_id):
    return update_staffs(course_id)

@staff__bp.route('/delete/<uuid:course_id>', methods=['DELETE'])
def delete_staff(course_id):
    return delete_staffs(course_id)


@staff__bp.route('/leave', methods=['POST'])
def leave_staff():
    return relieve()


