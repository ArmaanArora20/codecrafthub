from flask import Flask, request, jsonify, render_template
import json
import os
from datetime import datetime

app = Flask(__name__)

DATA_FILE = "courses.json"

VALID_STATUS = [
    "Not Started",
    "In Progress",
    "Completed"
]


def initialize_data_file():
    """
    Create courses.json if it does not exist.
    """
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump([], file)


def load_courses():
    """
    Load courses from the JSON file.
    """
    initialize_data_file()

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []

    except OSError:
        return []


def save_courses(courses):
    """
    Save courses to the JSON file.
    """
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(courses, file, indent=4)

        return True

    except OSError:
        return False


def is_valid_date(date_string):
    """
    Validate date format (YYYY-MM-DD).
    """
    try:
        datetime.strptime(date_string, "%Y-%m-%d")
        return True

    except ValueError:
        return False

@app.route("/")
def home():
    """
    Render the main dashboard.
    """
    return render_template("index.html")

@app.route("/api/courses", methods=["POST"])
def add_course():
    """
    Add a new course.
    """
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body cannot be empty"}), 400

    required_fields = [
        "name",
        "description",
        "target_date",
        "status"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify(
                {"error": f"Missing required field: {field}"}
            ), 400

    if data["status"] not in VALID_STATUS:
        return jsonify(
            {"error": "Invalid status value"}
        ), 400

    if not is_valid_date(data["target_date"]):
        return jsonify(
            {"error": "Invalid date format. Use YYYY-MM-DD"}
        ), 400

    courses = load_courses()

    new_id = 1
    if courses:
        new_id = max(course["id"] for course in courses) + 1

    new_course = {
        "id": new_id,
        "name": data["name"],
        "description": data["description"],
        "target_date": data["target_date"],
        "status": data["status"],
        "created_at": datetime.now().isoformat()
    }

    courses.append(new_course)

    if not save_courses(courses):
        return jsonify(
            {"error": "Unable to save course data."}
        ), 500

    return jsonify(new_course), 201


@app.route("/api/courses", methods=["GET"])
def get_all_courses():
    """
    Retrieve all courses.
    """
    courses = load_courses()
    return jsonify(courses), 200


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    """
    Retrieve a specific course.
    """
    courses = load_courses()

    for course in courses:
        if course["id"] == course_id:
            return jsonify(course), 200

    return jsonify(
        {"error": "Course not found"}
    ), 404


@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    """
    Update an existing course.
    """
    courses = load_courses()
    data = request.get_json()

    if not data:
        return jsonify(
            {"error": "Request body cannot be empty"}
        ), 400

    for course in courses:
        if course["id"] == course_id:

            if "name" in data:
                course["name"] = data["name"]

            if "description" in data:
                course["description"] = data["description"]

            if "target_date" in data:
                if not is_valid_date(data["target_date"]):
                    return jsonify(
                        {"error": "Invalid date format. Use YYYY-MM-DD"}
                    ), 400

                course["target_date"] = data["target_date"]

            if "status" in data:
                if data["status"] not in VALID_STATUS:
                    return jsonify(
                        {"error": "Invalid status value"}
                    ), 400

                course["status"] = data["status"]

            if not save_courses(courses):
                return jsonify(
                    {"error": "Unable to save course data."}
                ), 500

            return jsonify(course), 200

    return jsonify(
        {"error": "Course not found"}
    ), 404


@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    """
    Delete a course.
    """
    courses = load_courses()

    for course in courses:
        if course["id"] == course_id:
            courses.remove(course)

            if not save_courses(courses):
                return jsonify(
                    {"error": "Unable to save course data."}
                ), 500

            return jsonify(
                {"message": "Course deleted successfully"}
            ), 200

    return jsonify(
        {"error": "Course not found"}
    ), 404

@app.route("/api/courses/stats", methods=["GET"])
def get_course_statistics():
    """
    Return statistics about the courses.
    """
    courses = load_courses()

    statistics = {
        "total_courses": len(courses),
        "Not Started": 0,
        "In Progress": 0,
        "Completed": 0
    }

    for course in courses:
        status = course["status"]

        if status in statistics:
            statistics[status] += 1

    return jsonify(statistics), 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))