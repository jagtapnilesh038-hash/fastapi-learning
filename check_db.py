from database import engine
from sqlalchemy import text

with engine.connect() as db:
    result = db.execute(text("""
        SELECT column_name
        FROM information_schema.columns
        WHERE table_schema = 'public'
        AND table_name = 'product'
        ORDER BY ordinal_position
    """))

    print(result.fetchall())