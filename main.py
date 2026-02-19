from fastapi import FastAPI, HTTPException
from typing import List, Optional
from models import Student, Feedback
from database import students
from nlp_utils import analyze_sentiment, smart_search

app = FastAPI (
    title = "AI-Powered Student RESTful API",
    version = "1.0.0"
)

# # UPDATE
# @app.put(f"/students/{student_id}")
# def update_student(student_id: int, updated_student: Student):

# # NLP Sentiment
# @app.post("/analyze-feedback")
# def analyze_feedback

# Smart Search
@app.get("/search")
def search_students(query: str):
    results = smart_search(students, query)
    if not results:
        raise HTTPException(status_code = 404, detail = "No matchin students found")
    return{"count": len(results), "students": results}