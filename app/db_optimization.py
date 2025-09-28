from sqlalchemy import select
from app.database import SessionLocal, User 

def get_user_by_email(email: str):
    with SessionLocal() as session:
        stmt = select(User).where(User.email == email)
        return session.execute(stmt).scalars().first()
