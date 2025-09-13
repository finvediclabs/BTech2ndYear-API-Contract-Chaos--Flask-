
from flask import Flask, jsonify, request
import json
import os
from flask import make_response

app = Flask(__name__)

DATA_FILE = os.path.join(os.path.dirname(__file__), 'courses.json')

def load_courses():
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_courses(courses):
    with open(DATA_FILE, 'w') as f:
        json.dump(courses, f, indent=4)

@app.route('/')
def home():
    resp = make_response("API Contract Chaos (Flask) - Course Catalog API")
    # CORS misconfiguration: only allow GET, missing other headers
    resp.headers['Access-Control-Allow-Origin'] = '*'
    resp.headers['Access-Control-Allow-Methods'] = 'GET'
    return resp

@app.route('/courses', methods=['GET'])
def get_courses():
    courses = load_courses()
    # Schema mismatch: rename 'name' to 'title', 'credits' to 'credit_hours', omit 'code', change 'id' to string
    mismatched = [
        {
            "courseId": str(c["id"]),
            "title": c["name"],
            "credit_hours": str(c["credits"])
        } for c in courses
    ]
    resp = make_response(jsonify(mismatched))
    resp.headers['Access-Control-Allow-Origin'] = '*'
    resp.headers['Access-Control-Allow-Methods'] = 'GET'
    resp.status_code = 201  # Wrong status code: should be 200
    return resp

@app.route('/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    courses = load_courses()
    course = next((c for c in courses if c['id'] == course_id), None)
    if course:
        # Schema mismatch: rename 'name' to 'title', 'credits' to 'credit_hours', omit 'code', change 'id' to string
        mismatched = {
            "courseId": str(course["id"]),
            "title": course["name"],
            "credit_hours": str(course["credits"])
        }
        resp = make_response(jsonify(mismatched))
        resp.headers['Access-Control-Allow-Origin'] = '*'
        resp.headers['Access-Control-Allow-Methods'] = 'GET'
        resp.status_code = 201  # Wrong status code: should be 200
        return resp
    resp = make_response(jsonify({"error": "Course not found"}))
    resp.headers['Access-Control-Allow-Origin'] = '*'
    resp.headers['Access-Control-Allow-Methods'] = 'GET'
    resp.status_code = 200  # Wrong status code: should be 404
    return resp

@app.route('/courses', methods=['POST'])
def add_course():
    courses = load_courses()
    data = request.get_json()
    new_id = max([c['id'] for c in courses], default=0) + 1
    course = {
        "id": new_id,
        "code": data.get("code"),
        "name": data.get("name"),
        "credits": data.get("credits")
    }
    courses.append(course)
    save_courses(courses)
    resp = make_response(jsonify(course))
    resp.headers['Access-Control-Allow-Origin'] = '*'
    resp.headers['Access-Control-Allow-Methods'] = 'POST'
    resp.status_code = 201
    return resp

@app.route('/courses/<int:course_id>', methods=['PUT'])
def update_course(course_id):
    courses = load_courses()
    data = request.get_json()
    for course in courses:
        if course['id'] == course_id:
            course.update({
                "code": data.get("code", course["code"]),
                "name": data.get("name", course["name"]),
                "credits": data.get("credits", course["credits"])
            })
            save_courses(courses)
            resp = make_response(jsonify(course))
            resp.headers['Access-Control-Allow-Origin'] = '*'
            resp.headers['Access-Control-Allow-Methods'] = 'PUT'
            return resp
    resp = make_response(jsonify({"error": "Course not found"}))
    resp.headers['Access-Control-Allow-Origin'] = '*'
    resp.headers['Access-Control-Allow-Methods'] = 'PUT'
    resp.status_code = 404
    return resp

@app.route('/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    courses = load_courses()
    new_courses = [c for c in courses if c['id'] != course_id]
    resp = make_response()
    resp.headers['Access-Control-Allow-Origin'] = '*'
    resp.headers['Access-Control-Allow-Methods'] = 'DELETE'
    if len(new_courses) == len(courses):
        resp.set_data(json.dumps({"error": "Course not found"}))
        resp.mimetype = 'application/json'
        resp.status_code = 200  # Wrong status code: should be 404
        return resp
    save_courses(new_courses)
    resp.status_code = 202  # Wrong status code: should be 204
    return resp

if __name__ == '__main__':
    app.run(debug=True)
