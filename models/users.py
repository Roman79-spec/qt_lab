from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from models import Base

class Users(Base):
    __tablename__='users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    surname: Mapped[str] = mapped_column(String(70))
    name: Mapped[str] = mapped_column(String(70))
    middlename: Mapped[str] = mapped_column(String(70), nullable=True)
    role: Mapped[str] = mapped_column(String(70), default='user')
    login: Mapped[str] = mapped_column(String(100), unique=True)
    hashed_password: Mapped[str] = mapped_column(String)

