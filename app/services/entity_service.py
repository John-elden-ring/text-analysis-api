from app.models.ml_models import MLModels
from app.models.schemas import Entity, EntityResult
from typing import List


class EntityService:
    def __init__(self):
        self.models = MLModels()

    def extract_entities(self, text: str) -> EntityResult:
        """
        Extract named entities from text
        """
        doc = self.models.nlp(text)

        entities: List[Entity] = []
        for ent in doc.ents:
            entities.append(Entity(
                text=ent.text,
                label=ent.label_,
                start=ent.start_char,
                end=ent.end_char
            ))

        return EntityResult(
            entities=entities,
            entity_count=len(entities)
        )