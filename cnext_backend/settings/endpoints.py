from cnext_backend.settings.config import Settings

settings = Settings()

class Endpoints():

    MEDIA_IMAGE_URL = "https://cache.careers360.mobi/media/"
    COACHING_WEB_URL = f"https://www{settings.SESSION_DOMAIN_NAME}/"
    ASSETS_URL = "https://cnextassets.careers360.com/"
    S3_BUCKET = "type bucket name here"