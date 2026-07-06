from sqlalchemy.orm import Session
from app.models.concept import Concept


class ConceptRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_name(self, concept_name: str) -> Concept | None:
        return self.db.query(Concept).filter(Concept.name == concept_name).first()

    def create_if_missing(self, concept_name: str, prerequisite_concept: str | None = None) -> Concept:
        concept = self.get_by_name(concept_name)
        if concept:
            return concept
        concept = Concept(name=concept_name, prerequisite_concept=prerequisite_concept)
        self.db.add(concept)
        self.db.commit()
        self.db.refresh(concept)
        return concept