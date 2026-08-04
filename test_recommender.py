import pytest
from recommender import load_songs, MusicRecommender, UserProfile, ReliabilityMetrics

@pytest.fixture
def sample_songs():
    return load_songs("data.csv")

@pytest.fixture
def recommender(sample_songs):
    return MusicRecommender(sample_songs)

@pytest.fixture
def user_profile():
    return UserProfile(
        user_id="test_user",
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.8,
        target_danceability=0.75,
        target_tempo_bpm=120
    )

def test_load_songs(sample_songs):
    assert len(sample_songs) > 0
    assert 'title' in sample_songs[0]
    assert 'genre' in sample_songs[0]

def test_recommender_initialization(recommender, sample_songs):
    assert recommender.songs is not None
    assert len(recommender.songs) == len(sample_songs)

def test_score_song(recommender):
    test_song = {
        'id': 1,
        'title': 'Test Song',
        'artist': 'Test Artist',
        'genre': 'pop',
        'mood': 'happy',
        'energy': 0.8,
        'tempo_bpm': 120,
        'valence': 0.7,
        'danceability': 0.75,
        'acousticness': 0.2
    }

    user_prefs = {
        'genre': 'pop',
        'mood': 'happy',
        'target_energy': 0.8,
        'target_danceability': 0.75,
        'target_tempo_bpm': 120
    }

    score, reasons = recommender.score_song(user_prefs, test_song)
    assert score > 0
    assert len(reasons) > 0

def test_calculate_confidence(recommender, user_profile):
    confidence = recommender.calculate_confidence(5.0, user_profile)
    assert 0 <= confidence <= 100

def test_recommend(recommender, user_profile):
    user_prefs = {
        'genre': 'pop',
        'mood': 'happy',
        'target_energy': 0.8,
        'target_danceability': 0.75,
        'target_tempo_bpm': 120
    }

    recommendations = recommender.recommend(user_prefs, user_profile, k=5)
    assert len(recommendations) > 0
    assert len(recommendations) <= 5

def test_validate_recommendations(recommender, user_profile):
    user_prefs = {
        'genre': 'pop',
        'mood': 'happy',
        'target_energy': 0.8,
        'target_danceability': 0.75,
        'target_tempo_bpm': 120
    }

    recommendations = recommender.recommend(user_prefs, user_profile, k=5)
    validation = recommender.validate_recommendations(recommendations, user_prefs)

    assert 'average_score' in validation
    assert 'average_confidence' in validation
    assert 'genre_bias' in validation

def test_genre_bias_detection(recommender):
    test_recs = [
        {'genre': 'pop', 'title': 'Song 1'},
        {'genre': 'pop', 'title': 'Song 2'},
        {'genre': 'pop', 'title': 'Song 3'},
    ]

    bias = recommender.metrics.calculate_genre_bias(test_recs)
    assert 'pop' in bias
    assert bias['pop']['is_biased'] == True

def test_recommendation_quality(recommender, user_profile):
    ratings = {1: 5, 2: 4, 3: 3}
    user_profile.rated_songs = ratings
    quality = recommender.metrics.calculate_recommendation_quality(ratings)
    assert 0 <= quality <= 1

def test_user_profile_creation(user_profile):
    assert user_profile.user_id == "test_user"
    assert user_profile.favorite_genre == "pop"
    assert user_profile.target_energy == 0.8

def test_reliability_metrics():
    metrics = ReliabilityMetrics()
    metrics.add_rating(1, 5, ['pop'])
    assert metrics.recommendations_made == 0
    assert len(metrics.user_ratings) == 1

def test_save_and_load_history(recommender, user_profile, tmp_path):
    history_file = tmp_path / "test_history.json"
    recommender.save_user_history(user_profile, str(history_file))
    assert history_file.exists()

    loaded = recommender.load_user_history(str(history_file))
    assert loaded['user_id'] == "test_user"
    assert loaded['favorite_genre'] == "pop"
