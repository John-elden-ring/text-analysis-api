from app.models.ml_models import MLModels
from app.models.schemas import EmotionResult


class EmotionService:
    def __init__(self):
        self.models = MLModels()

    def analyze_emotion(self, text: str) -> EmotionResult:
        """
        Analyze emotion in text
        Returns the dominant emotion and all emotion scores
        """
        results = self.models.emotion_classifier(text)[0]

        # Sort by score to get the highest
        sorted_results = sorted(results, key=lambda x: x['score'], reverse=True)

        emotion = sorted_results[0]['label']
        confidence = sorted_results[0]['score']

        # Create dictionary of all scores
        all_scores = {item['label']: round(item['score'], 4) for item in results}

        return EmotionResult(
            emotion=emotion,
            confidence=round(confidence, 4),
            all_scores=all_scores
        )