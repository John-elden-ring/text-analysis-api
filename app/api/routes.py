from fastapi import APIRouter, HTTPException
from app.models.schemas import (
    TextInput, EmotionResult, SentimentResult,
    EntityResult, CombinedAnalysisResult,
    RelationshipResult
)
from app.services.emotion_service import EmotionService
from app.services.sentiment_service import SentimentService
from app.services.entity_service import EntityService
from app.services.relationship_service import RelationshipService
router = APIRouter()

# Initialize services
emotion_service = EmotionService()
sentiment_service = SentimentService()
entity_service = EntityService()
relationship_service = RelationshipService()

@router.post("/analyze/emotion", response_model=EmotionResult)
async def analyze_emotion(input_data: TextInput):
    """
    Analyze emotion in the provided text.
    Returns the dominant emotion and confidence scores for all emotions.
    """
    try:
        result = emotion_service.analyze_emotion(input_data.text)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze/sentiment", response_model=SentimentResult)
async def analyze_sentiment(input_data: TextInput):
    """
    Analyze sentiment (positive/negative) in the provided text.
    """
    try:
        result = sentiment_service.analyze_sentiment(input_data.text)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze/entities", response_model=EntityResult)
async def extract_entities(input_data: TextInput):
    """
    Extract named entities (persons, organizations, locations, etc.) from text.
    """
    try:
        result = entity_service.extract_entities(input_data.text)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze/all", response_model=CombinedAnalysisResult)
async def analyze_all(input_data: TextInput):
    """
    Perform all analyses: emotion, sentiment, and entity extraction.
    """
    try:
        emotion = emotion_service.analyze_emotion(input_data.text)
        sentiment = sentiment_service.analyze_sentiment(input_data.text)
        entities = entity_service.extract_entities(input_data.text)

        return CombinedAnalysisResult(
            text=input_data.text,
            emotion=emotion,
            sentiment=sentiment,
            entities=entities,
            relationships=rela
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "API is running"}


@router.post("/analyze/relationships", response_model=RelationshipResult)
async def extract_relationships(input_data: TextInput):
    """
    Extract relationships between entities in the text.
    Shows subject-verb-object relationships and entity connections.
    """
    try:
        result = relationship_service.extract_relationships(input_data.text)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze/all", response_model=CombinedAnalysisResult)
async def analyze_all(input_data: TextInput):
    """
    Perform all analyses: emotion, sentiment, entity extraction, and relationships.
    """
    try:
        emotion = emotion_service.analyze_emotion(input_data.text)
        sentiment = sentiment_service.analyze_sentiment(input_data.text)
        entities = entity_service.extract_entities(input_data.text)
        relationships = relationship_service.extract_relationships(input_data.text)  # ADD THIS

        return CombinedAnalysisResult(
            text=input_data.text,
            emotion=emotion,
            sentiment=sentiment,
            entities=entities,
            relationships=relationships  # ADD THIS
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))