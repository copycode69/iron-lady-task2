from fastapi import FastAPI, Depends, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app import models, crud, database, ai_utils

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()
templates = Jinja2Templates(directory="templates")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Pydantic models
class FeedbackCreate(BaseModel):
    student_name: str
    course_name: str
    feedback_text: str

# Routes
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/feedback/")
def add_feedback(data: FeedbackCreate, db: Session = Depends(get_db)):
    fb = crud.create_feedback(db, data.student_name, data.course_name, data.feedback_text)
    return {"id": fb.id, "student_name": fb.student_name, "course_name": fb.course_name, "feedback_text": fb.feedback_text}

@app.get("/feedback/")
def list_feedbacks(db: Session = Depends(get_db)):
    feedbacks = crud.get_feedbacks(db)
    return [{"id": f.id, "student_name": f.student_name, "course_name": f.course_name, "feedback_text": f.feedback_text} for f in feedbacks]

@app.delete("/feedback/{feedback_id}")
def delete_feedback(feedback_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_feedback(db, feedback_id)
    if deleted:
        return {"message": "Deleted successfully"}
    return {"message": "Feedback not found"}

@app.put("/feedback/{feedback_id}")
def update_feedback(feedback_id: int, data: FeedbackCreate, db: Session = Depends(get_db)):
    fb = crud.update_feedback(db, feedback_id, data.student_name, data.course_name, data.feedback_text)
    if fb:
        return {"id": fb.id, "student_name": fb.student_name, "course_name": fb.course_name, "feedback_text": fb.feedback_text}
    return {"message": "Feedback not found"}

@app.post("/feedback/summarize/")
def summarize_feedback(data: dict):
    text = data.get("feedback_text", "")
    summary = ai_utils.summarize_feedback(text)
    return {"summary": summary}
