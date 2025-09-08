from databases import Database
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String

DATABASE_URL =  "postgresql+asyncpg://myuser:mypassword@localhost:5432/testdb"


database = Database(DATABASE_URL)
metadata = MetaData()

users = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String(50)),
    Column("email", String(50))
)

engine = create_engine(DATABASE_URL.replace("+asyncpg", ""))
metadata.create_all(engine)
