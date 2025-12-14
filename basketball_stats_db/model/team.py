from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import Integer, String 

from basketball_stats_db.model.common.audit import AuditMixin
from basketball_stats_db.model.base import Base

class Game(AuditMixin, Base):
    __tablename__ = "teams"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    location: Mapped[str] = mapped_column(String, nullable=False)
    mascot: Mapped[str] = mapped_column(String, nullable=False)