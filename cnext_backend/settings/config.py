import os, urllib
from dotenv import load_dotenv
load_dotenv('.env')

class Settings():
    VERSION = "0.0.1"
    PROJECT_NAME = "core-360-backend"
    DESCRIPTION = "Django hackathon project"
    FACET_META_PATTERN_ID = 86
    DETAIL_META_PATTERN_ID = 87
    FACET_ROW_PER_PAGE = 30
    NEAR_ME_DISTANCE = 60
    COACHING_MODE  = {1:"Online",2:"Classroom",3:"hybrid"}
    SESSION_DOMAIN_NAME: str = os.getenv("SESSION_DOMAIN_NAME","")
    WEB_API_KEY: str = os.getenv('WEB_API_KEY')
    IMAGE_URL = "https://cache.careers360.mobi/media/"
    WEB_URL = "https://www.careers360.de/"

    DEBUG: bool = os.getenv('DEBUG', "False")
    ASSETS_URL: str = os.getenv('ASSETS_URL',"")
    S3_BUCKET_NAME: str = os.getenv("S3_BUCKET_NAME","")
    MASTER_DB_USER: str = os.getenv("MASTER_DB_USER", "")
    MASTER_DB_PASSWORD: str = urllib.parse.quote_plus(os.getenv("MASTER_DB_PASSWORD", ""))
    MASTER_DB_HOST: str = os.getenv("MASTER_DB_HOST", "localhost")
    MASTER_DB_PORT: str = os.getenv("MASTER_DB_PORT", 3306)  # default mysql port is 3306
    MASTER_DB_NAME: str = os.getenv("MASTER_DB_NAME", "django")

    SLAVE_DB_USER: str = os.getenv("SLAVE_DB_USER", "")
    SLAVE_DB_PASSWORD: str = urllib.parse.quote_plus(os.getenv("SLAVE_DB_PASSWORD", ""))
    SLAVE_DB_HOST: str = os.getenv("SLAVE_DB_HOST", "localhost")
    SLAVE_DB_PORT: str = os.getenv("SLAVE_DB_PORT", 3306)  # default mysql port is 3306
    SLAVE_DB_NAME: str = os.getenv("SLAVE_DB_NAME", "django")

    MASTER_DB_URL: str = f"mysql://{MASTER_DB_USER}:{MASTER_DB_PASSWORD}@{MASTER_DB_HOST}:{MASTER_DB_PORT}/{MASTER_DB_NAME}"
    SLAVE_DB_URL: str = f"mysql://{SLAVE_DB_USER}:{SLAVE_DB_PASSWORD}@{SLAVE_DB_HOST}:{SLAVE_DB_PORT}/{SLAVE_DB_NAME}"
    BACKEND_CORS_ORIGINS = [
        'https://www.careers360.com',
        'https://careers360.com',
        'http://www.careers360.com',
        'https://www.careers360.de',
        'http://www.careers360.de',
        'http://www.careers360.net',
        'https://www.careers360.net',
        'http://localhost:3000',
        'http://localhost:8000'
    ]

    REDIS_HOST : str = os.getenv("REDIS_HOST"," ")


# settings  = Settings()