from pydantic import BaseModel, Field


class AssessmentCreate(BaseModel):
    student_id: int
    subject: str
    assessment_name: str
    concept_name: str
    score_obtained: float = Field(ge=0)
    max_score: float = Field(gt=0)
    difficulty: float = Field(ge=1, le=5)
    time_taken_seconds: float = Field(ge=0)
    is_correct: int = Field(ge=0, le=1)
    question_text: str | None = None


class AssessmentResponse(BaseModel):
    id: int
    student_id: int
    subject: str
    assessment_name: str
    concept_name: str
    score_obtained: float
    max_score: float
    difficulty: float
    time_taken_seconds: float
    is_correct: int
    question_text: str | None = None

    model_config = {"from_attributes": True}