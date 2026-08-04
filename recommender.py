import csv
import json
import logging
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass, asdict
from datetime import datetime
from collections import Counter

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

@dataclass
class Song:
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    user_id: str
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    target_danceability: float
    target_tempo_bpm: float
    likes_acoustic: bool = False
    rated_songs: Dict[int, int] = None

    def __post_init__(self):
        if self.rated_songs is None:
            self.rated_songs = {}

class RecommendationResult:
    def __init__(self, song: Dict, score: float, reasons: List[str], confidence: float):
        self.song = song
        self.score = score
        self.reasons = reasons
        self.confidence = confidence

class ReliabilityMetrics:
    def __init__(self):
        self.recommendations_made = 0
        self.user_ratings = []
        self.genre_distribution = Counter()
        self.bias_scores = {}

    def add_rating(self, song_id: int, rating: int, genres: List[str]):
        self.user_ratings.append({'song_id': song_id, 'rating': rating})
        for genre in genres:
            self.genre_distribution[genre] += 1

    def calculate_genre_bias(self, recommendations: List[Dict]) -> Dict:
        """Detect if system is recommending too many songs from one genre."""
        rec_genres = Counter([r['genre'] for r in recommendations])
        total_recs = len(recommendations)

        bias_report = {}
        for genre, count in rec_genres.items():
            percentage = (count / total_recs) * 100 if total_recs > 0 else 0
            bias_report[genre] = {
                'count': count,
                'percentage': percentage,
                'is_biased': percentage > 40
            }

        logger.info(f"Genre bias report: {bias_report}")
        return bias_report

    def calculate_recommendation_quality(self, user_ratings: Dict[int, int]) -> float:
        """Calculate how well recommendations matched user preferences (0-1)."""
        if not user_ratings:
            return 0.5

        ratings = list(user_ratings.values())
        avg_rating = sum(ratings) / len(ratings) if ratings else 0
        quality_score = avg_rating / 5.0
        logger.info(f"Recommendation quality: {quality_score:.2f}")
        return quality_score

class MusicRecommender:
    def __init__(self, songs: List[Dict]):
        self.songs = songs
        self.metrics = ReliabilityMetrics()
        logger.info(f"Initialized recommender with {len(songs)} songs")

    def load_user_history(self, history_file: str) -> Optional[Dict]:
        """Load user's previous ratings and preferences from JSON file."""
        try:
            with open(history_file, 'r') as f:
                history = json.load(f)
                logger.info(f"Loaded user history from {history_file}")
                return history
        except FileNotFoundError:
            logger.info(f"No history file found at {history_file}")
            return None

    def save_user_history(self, user_profile: UserProfile, history_file: str):
        """Save user's ratings and preferences for future sessions."""
        history = {
            'user_id': user_profile.user_id,
            'favorite_genre': user_profile.favorite_genre,
            'favorite_mood': user_profile.favorite_mood,
            'rated_songs': user_profile.rated_songs
        }
        with open(history_file, 'w') as f:
            json.dump(history, f, indent=2)
        logger.info(f"Saved user history to {history_file}")

    def score_song(self, user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
        """Score a song based on user preferences (0-7 points)."""
        score = 0.0
        reasons = []

        if song['genre'].lower() == user_prefs.get('genre', '').lower():
            score += 2.0
            reasons.append("genre match (+2.0)")

        if song['mood'].lower() == user_prefs.get('mood', '').lower():
            score += 1.0
            reasons.append("mood match (+1.0)")

        target_energy = user_prefs.get('target_energy', 0.5)
        energy_sim = 1.5 * (1 - abs(song['energy'] - target_energy))
        energy_sim = max(0, energy_sim)
        score += energy_sim
        reasons.append(f"energy similarity (+{energy_sim:.2f})")

        target_danceability = user_prefs.get('target_danceability', 0.5)
        danceability_sim = 1.5 * (1 - abs(song['danceability'] - target_danceability))
        danceability_sim = max(0, danceability_sim)
        score += danceability_sim
        reasons.append(f"danceability similarity (+{danceability_sim:.2f})")

        target_tempo = user_prefs.get('target_tempo_bpm', 120)
        tempo_sim = 0.5 * max(0, 1 - (abs(song['tempo_bpm'] - target_tempo) / 40))
        score += tempo_sim
        reasons.append(f"tempo similarity (+{tempo_sim:.2f})")

        if song['acousticness'] <= 0.40:
            acousticness_sim = 0.5 * (1 - song['acousticness'])
        else:
            acousticness_sim = 0.0
        score += acousticness_sim
        reasons.append(f"acousticness match (+{acousticness_sim:.2f})")

        return (score, reasons)

    def calculate_confidence(self, score: float, user_profile: UserProfile) -> float:
        """Calculate confidence in a recommendation based on score and user history."""
        base_confidence = (score / 7.0) * 100

        if user_profile.rated_songs:
            history_boost = min(10, len(user_profile.rated_songs) * 2)
            base_confidence += history_boost

        return min(100, base_confidence)

    def recommend(self, user_prefs: Dict, user_profile: UserProfile, k: int = 5) -> List[RecommendationResult]:
        """Generate recommendations with confidence scores and explanations."""
        logger.info(f"Generating {k} recommendations for user {user_profile.user_id}")

        recommendations = []
        for song in self.songs:
            score, reasons = self.score_song(user_prefs, song)
            if score >= 2.0:
                confidence = self.calculate_confidence(score, user_profile)
                rec = RecommendationResult(song, score, reasons, confidence)
                recommendations.append(rec)

        recommendations.sort(key=lambda x: (-x.score, -x.confidence))
        self.metrics.recommendations_made += 1

        logger.info(f"Generated {len(recommendations)} qualified recommendations")
        return recommendations[:k]

    def validate_recommendations(self, recommendations: List[RecommendationResult], user_prefs: Dict) -> Dict:
        """Validate that recommendations actually match the user profile."""
        validation_report = {
            'total_recommendations': len(recommendations),
            'average_score': 0,
            'average_confidence': 0,
            'genre_bias': {},
            'mood_diversity': Counter(),
            'issues': []
        }

        if not recommendations:
            validation_report['issues'].append('No recommendations generated')
            return validation_report

        scores = [r.score for r in recommendations]
        confidences = [r.confidence for r in recommendations]

        validation_report['average_score'] = sum(scores) / len(scores)
        validation_report['average_confidence'] = sum(confidences) / len(confidences)

        genres = [r.song['genre'] for r in recommendations]
        moods = [r.song['mood'] for r in recommendations]

        validation_report['genre_bias'] = self.metrics.calculate_genre_bias(
            [r.song for r in recommendations]
        )
        validation_report['mood_diversity'] = dict(Counter(moods))

        if validation_report['average_confidence'] < 50:
            validation_report['issues'].append('Low average confidence in recommendations')

        for genre, stats in validation_report['genre_bias'].items():
            if stats['is_biased']:
                validation_report['issues'].append(
                    f"Potential bias: {genre} appears in {stats['percentage']:.0f}% of recommendations"
                )

        logger.info(f"Validation report: {validation_report}")
        return validation_report

    def get_recommendation_explanation(self, rec: RecommendationResult) -> str:
        """Generate a human-readable explanation for why a song was recommended."""
        explanation = f"🎵 {rec.song['title']} by {rec.song['artist']}\n"
        explanation += f"Score: {rec.score:.2f}/7.0 | Confidence: {rec.confidence:.0f}%\n"
        explanation += "Why: " + ", ".join(rec.reasons)
        return explanation

def load_songs(csv_path: str) -> List[Dict]:
    """Load songs from CSV file."""
    logger.info(f"Loading songs from {csv_path}...")
    songs = []
    try:
        with open(csv_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                row['id'] = int(row['id'])
                row['energy'] = float(row['energy'])
                row['tempo_bpm'] = float(row['tempo_bpm'])
                row['valence'] = float(row['valence'])
                row['danceability'] = float(row['danceability'])
                row['acousticness'] = float(row['acousticness'])
                songs.append(row)
        logger.info(f"Successfully loaded {len(songs)} songs")
    except FileNotFoundError:
        logger.error(f"CSV file not found: {csv_path}")
        return []

    return songs
