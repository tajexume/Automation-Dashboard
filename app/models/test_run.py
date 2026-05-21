from sqlalchemy import Integer, Column, String, DateTime
from datetime import datetime, UTC

from app.models.database import Base

class TestRun(Base):
    __tablename__ = "Test Runs"

    id = Column(Integer, primary_key=True, index=True, autoincrement="auto")

    filename = Column(String, nullable=False)

    passed = Column(Integer, default=0)

    failed = Column(Integer, default=0)

    uploaded_at = Column(DateTime, default=datetime.now(UTC))