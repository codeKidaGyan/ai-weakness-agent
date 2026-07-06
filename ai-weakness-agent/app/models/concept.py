from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.base import Base


class Topic(Base):
    __tablename__ = "topics"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)


class Concept(Base):
    __tablename__ = "concepts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=True)
    prerequisite_concept = Column(String, nullable=True)