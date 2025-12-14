from datetime import datetime

from sqlalchemy.orm import mapped_column, DateTime, Mapped, relationship, func
from sqlalchemy import Integer, ForeignKey

from basketball_stats_db.model.common.audit import AuditMixin
from basketball_stats_db.model.matchup import Matchup
from basketball_stats_db.model.base import Base


class Game(AuditMixin, Base):
    __tablename__ = "games"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    matchup_id: Mapped[int] = mapped_column(ForeignKey("team.id"))
    start_time: Mapped[DateTime] = mapped_column(DateTime(timezone=True))
    end_time: Mapped[DateTime] = mapped_column(DateTime(timezone=True))
    
    matchup: Mapped["Matchup"] = relationship(back_populates="matchups")
