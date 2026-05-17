from dotenv import load_dotenv
import os

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 120

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://taskflow_user:taskflow123@localhost/taskflow_db"
)