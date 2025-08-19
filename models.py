from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class Restaurant(Base):
    __tablename__ = "restaurants"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str]
    location: Mapped[str]
    cuisine: Mapped[str]
    rating: Mapped[int]
    map_link = Mapped[str]