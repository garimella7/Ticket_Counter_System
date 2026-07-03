from app.database.database import engine
from app.database.base import Base

# Ensures all models are imported
import app.models

Base.metadata.create_all(bind=engine)

print("Tables created successfully.")