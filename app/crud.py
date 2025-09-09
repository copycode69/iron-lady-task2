from sqlalchemy.orm import Session
from . import models

def create_feedback(db: Session, student_name: str, course_name: str, feedback_text: str):
    fb = models.Feedback(student_name=student_name, course_name=course_name, feedback_text=feedback_text)
    db.add(fb)
    db.commit()
    db.refresh(fb)
    return fb

def get_feedbacks(db: Session):
    return db.query(models.Feedback).all()

def delete_feedback(db: Session, feedback_id: int):
    fb = db.query(models.Feedback).filter(models.Feedback.id == feedback_id).first()
    if fb:
        db.delete(fb)
        db.commit()
    return fb
