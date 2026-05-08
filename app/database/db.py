from sqlalchemy import create_engine # pool 
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:password@localhost/document_db"  # Not implemented for  now 

# Creates database connection.
engine = create_engine(DATABASE_URL)

# Used for database queries.
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

 
# ---------------------------------------------------
# Note:
# Models are not created or used yet.
# The database path and configuration above
# are only example placeholders for now.
# ---------------------------------------------------