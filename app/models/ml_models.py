from transformers import pipeline
import spacy
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)


class MLModels:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(MLModels, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return

        logger.info("Initializing ML models...")

        try:
            # Initialize emotion classifier
            self.emotion_classifier = pipeline(
                "text-classification",
                model=settings.emotion_model,
                top_k=None
            )
            logger.info("Emotion classifier loaded")

            # Initialize sentiment analyzer
            self.sentiment_analyzer = pipeline(
                "sentiment-analysis",
                model=settings.sentiment_model,
                top_k=None
            )
            logger.info("Sentiment analyzer loaded")

            # Initialize NER model with auto-download
            try:
                self.nlp = spacy.load(settings.spacy_model)
                logger.info("Spacy NER model loaded")
            except OSError:
                logger.info(f"Downloading spacy model: {settings.spacy_model}")
                from spacy.cli import download
                download(settings.spacy_model)
                self.nlp = spacy.load(settings.spacy_model)
                logger.info("Spacy NER model downloaded and loaded")

            self._initialized = True
            logger.info("All models initialized successfully")

        except Exception as e:
            logger.error(f"Error initializing models: {str(e)}")
            raise
