from models import Base, engine

def init_db():
    from models.users import Users
    Base.metadata.create_all(bind=engine)

init_db()