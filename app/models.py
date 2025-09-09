from sqlalchemy import Column, Integer, String
from .database import Base

class Feedback(Base):
    __tablename__ = "feedbacks"
    id = Column(Integer, primary_key=True, index=True)
    student_name = Column(String)
    course_name = Column(String)
    feedback_text = Column(String)
