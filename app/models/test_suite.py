from sqlalchemy import Integer, Column, String, DateTime
from datetime import datetime, UTC

from app.models.database import Base

class TestSuite(Base):
    __tablename__ = "Test Suites"

    suite_name = Column(String, primary_key=True, unique=True, nullable=False)

    id = Column(Integer, index=True, autoincrement=True)

    lifetime_passes = Column(Integer, default=0)

    lifteime_fails = Column(Integer, default=0)

    last_ran = Column(DateTime, default=datetime.now(UTC))