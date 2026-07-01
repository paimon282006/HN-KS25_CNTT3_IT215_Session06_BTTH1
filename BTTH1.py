from fastapi import FastAPI, HTTPException

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

@app.post("/courses")
def create_course(course: dict):
    for c in courses:
        if c["code"] == course["code"]:
            raise HTTPException(status_code=400, detail="Code already exists")
    
    new_course = {
        "id": len(courses) + 1,
        "code": course["code"],
        "name": course["name"],
        "duration": course["duration"],
        "fee": course["fee"]
    }
    courses.append(new_course)
    return new_course

@app.get("/courses")
def get_courses(keyword: str = None, min_fee: float = None, max_fee: float = None):
    data = courses
    if keyword:
        temp = []
        for c in data:
            if keyword.lower() in c["code"].lower() or keyword.lower() in c["name"].lower():
                temp.append(c)
        data = temp
    if min_fee is not None:
        temp = []
        for c in data:
            if c["fee"] >= min_fee:
                temp.append(c)
        data = temp
    if max_fee is not None:
        temp = []
        for c in data:
            if c["fee"] <= max_fee:
                temp.append(c)
        data = temp
    return data

@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for c in courses:
        if c["id"] == course_id:
            return c
    raise HTTPException(status_code=404, detail="Course not found")

@app.put("/courses/{course_id}")
def update_course(course_id: int, course: dict):
    for c in courses:
        if c["id"] == course_id:
            c["code"] = course["code"]
            c["name"] = course["name"]
            c["duration"] = course["duration"]
            c["fee"] = course["fee"]
            return c
    raise HTTPException(status_code=404, detail="Course not found")

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for i in range(len(courses)):
        if courses[i]["id"] == course_id:
            return courses.pop(i)
    raise HTTPException(status_code=404, detail="Course not found")