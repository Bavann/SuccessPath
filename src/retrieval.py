import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class SchemeSearch:
    def __init__(self, data_path):
        self.data_path = Path(data_path)
        self.schemes = json.loads(self.data_path.read_text(encoding="utf-8"))
        self.documents = [
            " ".join([
                s["name"], s["category"], s["summary"], s["target_group"],
                " ".join(s["keywords"]), " ".join(s["documents"])
            ])
            for s in self.schemes
        ]
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
        self.matrix = self.vectorizer.fit_transform(self.documents)

    def search(self, query, limit=3):
        query_vector = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vector, self.matrix).flatten()
        ranked = scores.argsort()[::-1][:limit]
        return [
            {"scheme": self.schemes[i], "score": float(scores[i])}
            for i in ranked if scores[i] > 0
        ]
