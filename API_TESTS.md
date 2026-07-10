# CodeCraftHub API Testing

## 1. Add Course

```bash
curl -X POST http://127.0.0.1:5000/api/courses \
-H "Content-Type: application/json" \
-d '{
"name":"Python Basics",
"description":"Learn Python fundamentals",
"target_date":"2025-12-31",
"status":"Not Started"
}'
```

---

## 2. Get All Courses

```bash
curl http://127.0.0.1:5000/api/courses
```

---

## 3. Get Specific Course

```bash
curl http://127.0.0.1:5000/api/courses/1
```

---

## 4. Update Course

```bash
curl -X PUT http://127.0.0.1:5000/api/courses/1 \
-H "Content-Type: application/json" \
-d '{
"status":"Completed"
}'
```

---

## 5. Delete Course

```bash
curl -X DELETE http://127.0.0.1:5000/api/courses/1
```

---

## Error Cases

### Missing field

Remove one required field from POST request.

Expected:

```
400 Bad Request
```

---

### Invalid Status

```
Learning
```

Expected:

```
400 Bad Request
```

---

### Invalid Date

```
31-12-2025
```

Expected:

```
400 Bad Request
```

---

### Course Not Found

```
GET /api/courses/999
```

Expected:

```
404 Not Found
```