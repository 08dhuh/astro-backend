import os
from sqlmodel import Session, select
#from sqlalchemy.sql import text
from schema.hr_models import Isochrone, ZAMS, StarCluster,ClusterUBV
from schema.database import engine, DATABASE_PATH

# def get_existing_tables():
#     """Returns a list of tables in the database."""
#     with Session(engine) as session:
#         query = text("SELECT name FROM sqlite_master WHERE type='table';")
#         tables = session.exec(query).all()
#         return tables

# if __name__ == "__main__":
#     tables = get_existing_tables()
#     if tables:
#         print(f"Tables: {tables}")
#     else:
#         print("No tables found. Run `python -m app.database.init_db` to initialise.")

def is_database_ready():
    """Check if tables exist and have data."""
    if not os.path.exists(DATABASE_PATH) or os.path.getsize(DATABASE_PATH) == 0:
        return False
    with Session(engine) as session:
        has_isochrones = session.exec(select(Isochrone)).first() is not None
        has_zams = session.exec(select(ZAMS)).first() is not None
        has_clusters = session.exec(select(StarCluster)).first() is not None
        has_ubv = session.exec(select(ClusterUBV)).first() is not None

        return has_isochrones and has_zams and has_clusters and has_ubv