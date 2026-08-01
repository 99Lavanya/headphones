from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# SQLite database URL
# DATABASE_URL = "mysql+pymysql://root:12345@localhost:3306/headphones_db"
DATABASE_URL = "mysql://avnadmin:AVNS_s35NRpOy5edFfQRl8M9@project-lavanyakalamata54-e8a2.d.aivencloud.com:11926/defaultdb?ssl-mode=REQUIRED"

# Create database engine
engine = create_engine(
    DATABASE_URL,echo=True
   
)

# Create session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for models
Base = declarative_base()


# Dependency to get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
