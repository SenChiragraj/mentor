from sqlalchemy import Column, Integer, String, JSON
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    options = Column(JSON)
    answer = Column(String)
    concept = Column(String, index=True)
    difficulty = Column(String, index=True)
    marks = Column(Integer)
    embedding = Column(JSON)


class Attempt(Base):
    __tablename__ = "attempts"

    id = Column(Integer, primary_key=True)
    studentId = Column(String, index=True)
    answers = Column(JSON)


class Assignment(Base):
    __tablename__ = "assignments"

    id = Column(Integer, primary_key=True)
    studentId = Column(String)
    courseId = Column(String)
    status = Column(String)

class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    description = Column(String)

class Module(Base):
    __tablename__ = "modules"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    courseId = Column(String, index=True)