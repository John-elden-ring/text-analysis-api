from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class TextInput(BaseModel):
    text: str = Field(..., min_length=1, description="Text to analyze")

class EmotionResult(BaseModel):
    emotion: str
    confidence: float
    all_scores: Dict[str, float]

class SentimentResult(BaseModel):
    sentiment: str
    confidence: float
    scores: Dict[str, float]

class Entity(BaseModel):
    text: str
    label: str
    start: int
    end: int

class EntityResult(BaseModel):
    entities: List[Entity]
    entity_count: int

class CombinedAnalysisResult(BaseModel):
    text: str
    emotion: EmotionResult
    sentiment: SentimentResult
    entities: EntityResult

class Relationship(BaseModel):
    subject: str
    relation: str
    object: str
    confidence: float

class RelationshipResult(BaseModel):
    relationships: List[Relationship]
    relationship_count: int
    dependency_tree: Optional[str] = None

# Update CombinedAnalysisResult to include relationships
class CombinedAnalysisResult(BaseModel):
    text: str
    emotion: EmotionResult
    sentiment: SentimentResult
    entities: EntityResult
    relationships: RelationshipResult