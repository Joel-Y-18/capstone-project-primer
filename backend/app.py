from flask import Flask, jsonify, request
from flask_cors import CORS

import db

app = Flask(__name__)
CORS(app)

# Instructions
# - Use the functions in backend/db.py in your implementation.
# - You are free to use additional data structures in your solution
# - You must define and tell your tutor one edge case you have devised and how you have addressed this

@app.route("/students")
def get_students():
    """
    Route to fetch all students from the database
    return: Array of student objects
    """
    
    try:
        students = db.get_all_students()
        return jsonify(students)
    except Exception as e:
        return jsonify("Internal server error"), 404
    # return jsonify([
    #     {'course': 'COMP1531', 'id': 1, 'mark': 85, 'name': 'Alice Zhang'},
    #     {'course': 'COMP1531', 'id': 2, 'mark': 72, 'name': 'Bob Smith'}
    # ]), 200


@app.route("/students", methods=["POST"])
def create_student():
    """
    Route to create a new student
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The created student if successful
    """

    # Getting the request body - replace with your implementation
    student_data = request.json
    name = student_data.get("name")
    course = student_data.get("course")
    mark = student_data.get("mark")
    
    if mark == None:
        mark = 0
    
    if (type(name) != str or type(course) != str or type(mark) != int):
        return jsonify("incorrect format of body"), 404

    if (len(name) == 0 or len(course) == 0):
        return jsonify("name and course must be nonempty"), 404

    if (mark < 0 or mark > 100):
        return jsonify("mark must be between 0 and 100"), 404

    try:
        result = db.insert_student(name, course, mark)
        return jsonify(result)
    except Exception as e:
        return jsonify("Internal server error"), 404


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """
    Route to update student details by id
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The updated student if successful
    """

    student_data = request.json
    name = student_data.get("name")
    course = student_data.get("course")
    mark = student_data.get("mark")

    if (
        name != None and type(name) != str 
        or course != None and type(course) != str 
        or mark != None and type(mark) != int
    ):
        return jsonify("incorrect format of body"), 404

    if name != None and len(name) == 0:
        return jsonify("name must be nonempty"), 404
    if course != None and len(course) == 0:
        return jsonify("course must be nonempty"), 404
    if mark != None and (mark < 0 or mark > 100):
        return jsonify("mark must be between 0 and 100"), 404
    
    try:
        result = db.update_student(student_id, name, course, mark)
        if (result == None):
            return jsonify("Student with given id not found"), 404
        else:
            return jsonify(result), 200
    except Exception as e:
        return jsonify("Internal server error"), 404

@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """
    Route to delete student by id
    return: The deleted student
    """
    try:
        result = db.delete_student(student_id)
        if (result == None):
            return jsonify("Student with given id not found"), 404
        else:
            return jsonify("Deleted"), 200
    except Exception as e:
        return jsonify("Internal server error"), 404


@app.route("/stats")
def get_stats():
    """
    Route to show the stats of all student marks 
    return: An object with the stats (count, average, min, max)
    """
    
    all_students = []
    try:
        all_students = db.get_all_students()
    except Exception as e:
        return jsonify("Internal server error"), 404

    marks = list(map(lambda s: s["mark"], all_students))

    print("Fetched ", all_students, list(marks))
    count = len(all_students)
    mark_min = 0
    mark_max = 0
    mark_avg = 0
    if count != 0:
        mark_min = min(marks)
        mark_max = max(marks)
        mark_avg = sum(marks) / count

    return jsonify({
        "count": count,
        "min": mark_min,
        "max": mark_max,
        "average": mark_avg
    })
    


@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
