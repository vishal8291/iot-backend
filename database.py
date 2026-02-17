from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Note: 'mysql_db' matches the service name in docker-compose.yml
# Change 'mysql_db' to 'localhost'
# Change 'localhost' to 'host.docker.internal'
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:root@host.docker.internal:3306/iot_dashboard"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()