import streamlit as st
import json
from pathlib import Path
from datetime import datetime
from recommender import load_songs, MusicRecommender, UserProfile

st.set_page_config(
    page_title="AI Music Discovery Assistant",
    page_icon="🎵",
    layout="wide"
)

st.title("🎵 AI Music Discovery Assistant")
st.markdown("An intelligent music recommender with bias detection, confidence scoring, and user learning.")

DATA_FILE = "data.csv"
HISTORY_DIR = Path("user_histories")
HISTORY_DIR.mkdir(exist_ok=True)

if "recommender" not in st.session_state:
    songs = load_songs(DATA_FILE)
    st.session_state.recommender = MusicRecommender(songs)

if "user_profile" not in st.session_state:
    st.session_state.user_profile = None

if "recommendation_history" not in st.session_state:
    st.session_state.recommendation_history = []

if "current_recommendations" not in st.session_state:
    st.session_state.current_recommendations = []

recommender = st.session_state.recommender

st.sidebar.header("👤 User Profile")

user_id = st.sidebar.text_input("User ID (for saving preferences):", value="default_user")

col1, col2 = st.sidebar.columns(2)
with col1:
    favorite_genre = st.selectbox(
        "Favorite Genre",
        ["pop", "rock", "lofi", "jazz", "electronic", "indie pop", "ambient", "metal", "reggae", "hip hop", "synthwave", "folk", "soul", "dance"]
    )
with col2:
    favorite_mood = st.selectbox(
        "Favorite Mood",
        ["happy", "chill", "intense", "moody", "relaxed", "energetic", "peaceful", "focused", "sad", "melancholic", "aggressive", "confident", "celebratory"]
    )

col1, col2, col3 = st.sidebar.columns(3)
with col1:
    target_energy = st.slider("Target Energy", 0.0, 1.0, 0.6)
with col2:
    target_danceability = st.slider("Danceability", 0.0, 1.0, 0.6)
with col3:
    target_tempo = st.slider("Tempo (BPM)", 60, 180, 120)

load_history = st.sidebar.button("📂 Load Previous Preferences")
if load_history:
    history_file = HISTORY_DIR / f"{user_id}_history.json"
    if history_file.exists():
        with open(history_file, 'r') as f:
            history = json.load(f)
            favorite_genre = history.get('favorite_genre', favorite_genre)
            favorite_mood = history.get('favorite_mood', favorite_mood)
        st.sidebar.success("Preferences loaded!")
    else:
        st.sidebar.warning("No saved preferences found.")

if st.sidebar.button("✅ Save Profile"):
    user_profile = UserProfile(
        user_id=user_id,
        favorite_genre=favorite_genre,
        favorite_mood=favorite_mood,
        target_energy=target_energy,
        target_danceability=target_danceability,
        target_tempo_bpm=target_tempo
    )
    st.session_state.user_profile = user_profile

    history_file = HISTORY_DIR / f"{user_id}_history.json"
    recommender.save_user_history(user_profile, str(history_file))
    st.sidebar.success("Profile saved!")

if st.session_state.user_profile is None:
    st.session_state.user_profile = UserProfile(
        user_id=user_id,
        favorite_genre=favorite_genre,
        favorite_mood=favorite_mood,
        target_energy=target_energy,
        target_danceability=target_danceability,
        target_tempo_bpm=target_tempo
    )

st.divider()

col1, col2 = st.columns([2, 1])

with col1:
    st.header("🎧 Your Recommendations")

    user_prefs = {
        'genre': favorite_genre,
        'mood': favorite_mood,
        'target_energy': target_energy,
        'target_danceability': target_danceability,
        'target_tempo_bpm': target_tempo
    }

    num_recommendations = st.slider("Number of recommendations", 1, 10, 5)

    if st.button("🔍 Generate Recommendations", use_container_width=True):
        recommendations = recommender.recommend(user_prefs, st.session_state.user_profile, k=num_recommendations)
        st.session_state.current_recommendations = recommendations
        st.session_state.recommendation_history.append({
            'timestamp': datetime.now().isoformat(),
            'preferences': user_prefs,
            'recommendations': [r.song['id'] for r in recommendations]
        })

    if st.session_state.current_recommendations:
        recommendations = st.session_state.current_recommendations
        for idx, rec in enumerate(recommendations, 1):
            with st.container(border=True):
                col_rank, col_info = st.columns([0.5, 3])

                with col_rank:
                    st.metric("Rank", idx)

                with col_info:
                    st.subheader(f"{rec.song['title']}")
                    st.caption(f"By {rec.song['artist']} • {rec.song['genre'].title()}")

                col_score, col_conf = st.columns(2)
                with col_score:
                    st.metric("Match Score", f"{rec.score:.2f}/7.0")
                with col_conf:
                    st.metric("Confidence", f"{rec.confidence:.0f}%")

                with st.expander("📊 Why this song?"):
                    explanation = recommender.get_recommendation_explanation(rec)
                    st.code(explanation, language="text")

                rating = st.feedback("stars", key=f"rating_{rec.song['id']}")
                if rating is not None:
                    st.session_state.user_profile.rated_songs[rec.song['id']] = rating
                    recommender.metrics.add_rating(rec.song['id'], rating, [rec.song['genre']])
                    st.success(f"Thanks! You rated this {rating} stars.")
    elif st.session_state.recommendation_history:
        st.info("Generate recommendations to see results.")

with col2:
    st.header("📈 System Metrics")

    if st.session_state.recommendation_history:
        st.metric("Total Recommendations Made", recommender.metrics.recommendations_made)

        ratings = list(st.session_state.user_profile.rated_songs.values()) if st.session_state.user_profile.rated_songs else []
        if ratings:
            avg_rating = sum(ratings) / len(ratings)
            st.metric("Average User Rating", f"{avg_rating:.1f}/5")

        quality = recommender.metrics.calculate_recommendation_quality(st.session_state.user_profile.rated_songs)
        st.metric("Recommendation Quality", f"{quality:.0%}")

st.divider()

st.header("🔍 Validation & Analysis")

col1, col2 = st.columns(2)

with col1:
    if st.button("🛡️ Validate Recommendations", use_container_width=True):
        if st.session_state.current_recommendations:
            validation = recommender.validate_recommendations(st.session_state.current_recommendations, user_prefs)

            st.subheader("Validation Report")
            st.metric("Average Score", f"{validation['average_score']:.2f}/7.0")
            st.metric("Average Confidence", f"{validation['average_confidence']:.0f}%")

            st.subheader("Genre Distribution")
            for genre, stats in validation['genre_bias'].items():
                color = "🔴" if stats['is_biased'] else "🟢"
                st.write(f"{color} {genre}: {stats['percentage']:.0f}% ({stats['count']} songs)")

            if validation['issues']:
                st.subheader("⚠️ Issues Detected")
                for issue in validation['issues']:
                    st.warning(issue)
            else:
                st.success("✅ All validations passed!")
        else:
            st.warning("Generate recommendations first!")

with col2:
    if st.button("📊 Show Preference Analytics", use_container_width=True):
        st.subheader("Your Ratings")
        if st.session_state.user_profile.rated_songs:
            ratings_df = {
                'Song ID': list(st.session_state.user_profile.rated_songs.keys()),
                'Rating': list(st.session_state.user_profile.rated_songs.values())
            }
            st.table(ratings_df)
        else:
            st.info("No ratings yet. Rate songs to see analytics.")

        st.subheader("Genre Bias Tracking")
        if recommender.metrics.genre_distribution:
            genres_dict = dict(recommender.metrics.genre_distribution)
            st.bar_chart(genres_dict)
        else:
            st.info("No genre data yet.")

st.divider()

st.header("📚 Available Songs")
if st.checkbox("Show full song catalog"):
    songs_df = {
        'Title': [s['title'] for s in recommender.songs],
        'Artist': [s['artist'] for s in recommender.songs],
        'Genre': [s['genre'] for s in recommender.songs],
        'Mood': [s['mood'] for s in recommender.songs],
        'Energy': [f"{s['energy']:.2f}" for s in recommender.songs],
        'Tempo (BPM)': [f"{s['tempo_bpm']:.0f}" for s in recommender.songs],
    }
    st.table(songs_df)

st.divider()
st.caption("🤖 AI Music Discovery Assistant — powered by intelligent recommendation with bias detection and confidence scoring")
