import requests

URL = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"

HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
}


def emotion_detector(text_to_analyze):
    """Analyze text and return emotion scores, handling HTTP 400 responses."""
    payload = {
        "raw_document": {
            "text": text_to_analyze
        }
    }

    response = requests.post(URL, headers=HEADERS, json=payload)

    # A 400 response indicates that the submitted text is invalid.
    if response.status_code == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None
        }

    response.raise_for_status()
    formatted_response = response.json()
    emotions = formatted_response["emotionPredictions"][0]["emotion"]

    scores = {
        "anger": emotions["anger"],
        "disgust": emotions["disgust"],
        "fear": emotions["fear"],
        "joy": emotions["joy"],
        "sadness": emotions["sadness"]
    }

    scores["dominant_emotion"] = max(
        scores, key=lambda emotion: scores[emotion]
    )

    return scores
