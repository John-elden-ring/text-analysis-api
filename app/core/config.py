from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Text Analysis API"
    version: str = "1.0.0"
    debug: bool = True

    # Model configurations
    emotion_model: str = "bhadresh-savani/distilbert-base-uncased-emotion"
    #sentiment_model: str = "distilbert-base-uncased-finetuned-sst-2-english"
    sentiment_model: str = "cardiffnlp/twitter-roberta-base-sentiment"
    #spacy_model: str = "en_core_web_sm"
    spacy_model: str = "en_core_web_lg"

    class Config:
        env_file = ".env"


settings = Settings()