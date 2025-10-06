from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Text Analysis API"
    version: str = "1.0.0"
    debug: bool = True

    # Model configurations
    emotion_model: str = "bhadresh-savani/distilbert-base-uncased-emotion"
    sentiment_model: str = "distilbert-base-uncased-finetuned-sst-2-english"
    spacy_model: str = "en_core_web_sm"

    class Config:
        env_file = ".env"


settings = Settings()