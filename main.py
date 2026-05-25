from fastapi import FastAPI
from pydantic import BaseModel
import json
import os

app = FastAPI()
FILE_PATH = "courses.json"


class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str


def read_data():
    if not os.path.exists(FILE_PATH):
        return []
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def write_data(data):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


@app.get("/courses")
def get_courses():
    courses = read_data()
    return courses


@app.post("/courses")
def add_course(course: Course):
    
    courses = read_data()
    
   
    new_course = course.model_dump()
    courses.append(new_course)
    
    
    write_data(courses)
    
    return {"message": "수강기록이 성공적으로 추가되었습니다.", "data": new_course}