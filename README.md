# CodeCraftHub Learning Management System

## Overview

CodeCraftHub is a beginner-friendly REST API built using Flask.

It allows developers to manage learning courses without using a database.

Course information is stored in a JSON file.

---

## Features

- Create Courses
- View All Courses
- View One Course
- Update Courses
- Delete Courses
- JSON Storage
- Error Handling
- Date Validation
- Status Validation

---

## Technologies

- Python
- Flask
- JSON
- REST API

---

## Installation

Clone the repository.

Install dependencies.

```
pip install -r requirements.txt
```

---

## Run

```
python app.py
```

Server starts on

```
http://127.0.0.1:5000
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | /api/courses | Create Course |
| GET | /api/courses | Get All Courses |
| GET | /api/courses/<id> | Get One Course |
| PUT | /api/courses/<id> | Update Course |
| DELETE | /api/courses/<id> | Delete Course |

---

## Project Structure

```
codecrafthub/
│
├── app.py
├── courses.json
├── requirements.txt
├── README.md
└── API_TESTS.md
```

---

## Author

Armaan Arora