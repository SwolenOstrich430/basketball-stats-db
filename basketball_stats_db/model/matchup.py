from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import Integer, ForeignKey

from basketball_stats_db.model.team import Team
from basketball_stats_db.model.base import Base
from basketball_stats_db.model.common.audit import AuditMixin

class Matchup(AuditMixin, Base):
    __tablename__ = "matchups"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    home_team_id: Mapped[int] = mapped_column(ForeignKey("team.id"))
    away_team_id: Mapped[int] = mapped_column(ForeignKey("team.id"))

    home_team: Mapped["Team"] = relationship(back_populates="teams")
    away_team: Mapped["Team"] = relationship(back_populates="teams")
    