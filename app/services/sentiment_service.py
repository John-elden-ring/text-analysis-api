from app.models.ml_models import MLModels
from app.models.schemas import SentimentResult


class SentimentService:
    LABEL_MAPPING = {
        "LABEL_0": "NEGATIVE",
        "LABEL_1": "NEUTRAL",
        "LABEL_2": "POSITIVE"
    }

    def __init__(self):
        self.models = MLModels()

    def analyze_sentiment(self, text: str) -> SentimentResult:
        """
        Analyze sentiment (negative/neutral/positive) in text
        """
        results = self.models.sentiment_analyzer(text)[0]

        # Map raw labels to readable labels
        for r in results:
            r['label'] = self.LABEL_MAPPING.get(r['label'], r['label'])

        # Sort by score
        sorted_results = sorted(results, key=lambda x: x['score'], reverse=True)

        sentiment = sorted_results[0]['label']
        confidence = sorted_results[0]['score']

        scores = {item['label']: round(item['score'], 4) for item in results}

        return SentimentResult(
            sentiment=sentiment,
            confidence=round(confidence, 4),
            scores=scores
        )
