from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    PROJECT_NAME: str = "Travel Planner API"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./travel_planner.db")
    ART_API_URL: str = "https://api.artic.edu/api/v1"

settings = Settings()
