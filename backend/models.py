from pydantic import BaseModel
from typing import Optional

class AcademicRecord(BaseModel):
    roll_no: str
    name: str
    course: str
    year: str
    semester: str
    subject: str
    marks: float
    attendance: float
    grade: Optional[str] = None
