from sqlalchemy import text

from app.database.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT @@VERSION"))
        print(result.scalar())

    print("Database connection successful!")

except Exception as e:
    print(e)