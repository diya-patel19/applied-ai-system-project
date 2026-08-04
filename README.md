# 🎵 AI Music Discovery Assistant

An intelligent music recommender system with **Retrieval-Augmented Generation (RAG)**, **agentic workflows**, **bias detection**, and **reliability scoring**. This project extends a basic music recommender into a complete AI system that learns from user feedback and validates its own recommendations.

## 🎯 Project Goals

Build an AI system that:
- ✅ Retrieves songs from a curated database and matches them to user preferences (RAG)
- ✅ Uses an agentic workflow to score, validate, and explain recommendations
- ✅ Detects and reports bias in recommendations (genre distribution)
- ✅ Provides confidence scores for each recommendation
- ✅ Learns from user ratings and adapts over time
- ✅ Logs all decisions and maintains audit trails
- ✅ Validates recommendations against user profiles

## 🏗️ System Architecture

```
User Input → Profile Manager → RAG Retrieval → Scoring Agent → Validation Agent
                ↓                ↓                ↓                 ↓
          User History       Song Database    Confidence      Bias Detection
                                            Calculation        Quality Metrics
                                                ↓                 ↓
                                          Recommendations → Dashboard → User Feedback
```

See [diagrams/architecture.mmd](diagrams/architecture.mmd) for detailed architecture.

## 🚀 Features

### 1. **Retrieval-Augmented Generation (RAG)**
- Loads songs from `data.csv` (18 songs with features)
- Validates recommendations against actual song metadata
- Handles missing data gracefully with error logging

### 2. **Agentic Workflow**
The recommendation process follows a multi-step agent loop:
1. **Scoring Agent**: Scores each song against user preferences (0-7 points)
2. **Validation Agent**: Checks if recommendations match user profile
3. **Explanation Agent**: Generates human-readable reasoning
4. **Feedback Agent**: Incorporates user ratings into future recommendations

### 3. **Bias Detection & Mitigation**
- **Genre Bias Detection**: Identifies when >40% of recommendations come from one genre
- **Diversity Metrics**: Tracks mood and feature distribution
- **Bias Reporting**: Alerts user when bias is detected
- **Adaptive Weighting**: Can adjust recommendation weights based on bias reports

### 4. **Reliability Scoring System**
- **Confidence Scores (0-100%)**: Based on match score + user history
- **Quality Metrics**: Average user ratings, recommendation accuracy
- **Validation Reports**: Comprehensive analysis of each recommendation batch
- **Audit Logging**: Complete history of all recommendations and decisions

### 5. **User Learning & Persistence**
- Save user profiles to JSON for future sessions
- Load previous preferences automatically
- Incorporate rating feedback into recommendations
- Track user satisfaction over time

## 📦 Installation

### Requirements
- Python 3.8+
- Streamlit 1.28+

### Setup

```bash
# Clone or navigate to the project
cd applied-ai-system-project

# Create virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## 🎮 Usage

### Run the Streamlit App
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

### Command-Line Testing
```bash
python -m pytest test_recommender.py -v
```

### Agentic Workflow Example

```python
from recommender import load_songs, MusicRecommender, UserProfile

# Load songs from database (RAG)
songs = load_songs("data.csv")
recommender = MusicRecommender(songs)

# Define user profile
user = UserProfile(
    user_id="alice_001",
    favorite_genre="pop",
    favorite_mood="happy",
    target_energy=0.85,
    target_danceability=0.75,
    target_tempo_bpm=130
)

# Generate recommendations with agentic workflow
user_prefs = {
    'genre': 'pop',
    'mood': 'happy',
    'target_energy': 0.85,
    'target_danceability': 0.75,
    'target_tempo_bpm': 130
}

# Scoring agent generates recommendations
recommendations = recommender.recommend(user_prefs, user, k=5)

# Validation agent checks quality
validation = recommender.validate_recommendations(recommendations, user_prefs)

# Output with explanations
for rec in recommendations:
    print(recommender.get_recommendation_explanation(rec))
```

## 🧪 Testing

The project includes comprehensive tests for all AI components:

```bash
# Run all tests
pytest test_recommender.py -v

# Run specific test
pytest test_recommender.py::test_recommend -v

# Run with coverage
pytest test_recommender.py --cov=recommender
```

### Test Coverage
- ✅ Song loading and data validation
- ✅ Recommendation scoring algorithm
- ✅ Confidence calculation
- ✅ Bias detection
- ✅ Quality metrics
- ✅ User profile persistence
- ✅ Validation reports

## 📊 How Each AI Feature Works

### RAG (Retrieval-Augmented Generation)
The system retrieves songs from the CSV database and validates recommendations:
- **Retrieval**: Loads 18 songs with features (genre, mood, energy, tempo, danceability, acousticness)
- **Matching**: Scores each song against user preferences
- **Validation**: Ensures top recommendations actually match the user profile

### Agentic Workflow
Multi-step process with decision-making at each stage:
1. **Scoring Agent**: Evaluates all songs (0-7 point scale)
2. **Filtering**: Keeps only songs scoring ≥2.0
3. **Ranking**: Orders by score + confidence
4. **Validation**: Checks for bias and quality issues
5. **Explanation**: Generates reasons for each recommendation
6. **Feedback Loop**: Updates profile based on user ratings

### Confidence Scoring
```
Confidence = (Score / 7.0) × 100 + History Bonus
- Score component: 0-100% based on match quality
- History bonus: +2% per rated song (max +20%)
- Final range: 0-100%
```

### Bias Detection
```
Genre Bias = (Songs in Genre / Total Recommendations) × 100
- Yellow flag: >30% from one genre
- Red flag: >40% from one genre
- Detects genre diversity issues automatically
```

## 📈 Metrics & Dashboard

The Streamlit app includes a dashboard showing:
- **Recommendation Quality**: Based on average user ratings (0-100%)
- **Average Match Score**: How well recommendations matched user profile
- **Average Confidence**: System's confidence in recommendations
- **Genre Distribution**: Visual breakdown of recommended genres
- **Bias Alerts**: Warnings when genre bias is detected
- **User Rating Analytics**: Trends over time

## 🔐 Logging & Guardrails

All system actions are logged:
```
2024-01-15 10:23:45 - INFO - Initialized recommender with 18 songs
2024-01-15 10:24:12 - INFO - Generating 5 recommendations for user alice_001
2024-01-15 10:24:13 - INFO - Generated 5 qualified recommendations
2024-01-15 10:24:14 - INFO - Genre bias report: {'pop': {'count': 3, 'percentage': 60.0, 'is_biased': True}}
2024-01-15 10:24:15 - INFO - Recommendation quality: 0.82
```

### Guardrails
- ✅ Validates song data before scoring
- ✅ Checks for empty user preferences
- ✅ Prevents confidence scores >100%
- ✅ Detects and reports bias issues
- ✅ Handles missing user history gracefully
- ✅ Validates recommendations match user profile

## 📝 Project Structure

```
applied-ai-system-project/
├── app.py                    # Streamlit UI
├── recommender.py            # Core recommendation engine with AI features
├── test_recommender.py       # Comprehensive test suite
├── requirements.txt          # Python dependencies
├── data.csv                  # Song database (18 songs)
├── user_histories/           # User profile storage
├── diagrams/
│   └── architecture.mmd      # System architecture diagram
├── README.md                 # This file
└── assets/                   # Images and documentation
```

## 🎓 Learning Outcomes

This project demonstrates:
1. **RAG Implementation**: Data retrieval and validation
2. **Agentic Systems**: Multi-step decision-making with feedback loops
3. **Bias Detection**: Identifying and reporting algorithmic bias
4. **Testing & Validation**: Comprehensive test coverage for AI systems
5. **Logging & Observability**: Audit trails for AI decisions
6. **User-Centric AI**: Learning from feedback and adapting

## 🚀 Future Extensions

Possible enhancements:
- 🎵 Integration with real music APIs (Spotify, Apple Music)
- 📊 More sophisticated bias mitigation strategies
- 🤖 Fine-tuned model for mood/energy prediction
- 🔄 Collaborative filtering (recommend based on similar users)
- 📱 Mobile app version
- 🎯 A/B testing different recommendation algorithms

## 🤝 Contributing

To extend this project:
1. Add new songs to `data.csv`
2. Create new bias detection metrics in `ReliabilityMetrics`
3. Implement new recommendation algorithms in `MusicRecommender`
4. Add tests for new features in `test_recommender.py`

## 📄 License

This project is part of an educational AI systems course.

---

**Built with ❤️ as a complete AI system with RAG, agentic workflows, bias detection, and reliability scoring.**
