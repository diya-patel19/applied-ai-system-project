# 🚀 Setup Guide - AI Music Discovery Assistant

## Quick Start (5 minutes)

### 1. Install Dependencies
```bash
cd /Users/Diya/Documents/codepath/applied-ai-system-project

# Create and activate virtual environment (recommended)
python3 -m venv .venv
source .venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 2. Run the App
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

### 3. Run Tests
```bash
pytest test_recommender.py -v
```

## What You'll See

### Streamlit UI Features
- **Left Sidebar**: Set your music preferences (genre, mood, energy, tempo)
- **Main Panel**: Generate recommendations with confidence scores
- **Explanations**: Click expanders to see why each song was recommended
- **Ratings**: Star-rate songs to help the system learn
- **Metrics Dashboard**: View system performance and bias detection
- **Validation**: Check for genre bias and recommendation quality

### Key Features Demonstrated

#### 🎯 RAG (Retrieval-Augmented Generation)
- Songs loaded from `data.csv` (18 curated songs)
- Features: genre, mood, energy, tempo, danceability, acousticness
- Scoring validates recommendations against actual song data

#### 🤖 Agentic Workflow
1. Scoring Agent: Evaluates songs (0-7 point scale)
2. Validation Agent: Checks recommendation quality
3. Explanation Agent: Generates reasoning
4. Feedback Loop: Learns from your ratings

#### 🛡️ Bias Detection
- Detects when >40% of recommendations are from one genre
- Shows genre distribution chart
- Alerts when system is stuck in a musical rut

#### 📊 Confidence Scoring
- Each recommendation gets a 0-100% confidence score
- Based on match quality + user history
- Shows prediction uncertainty

#### 💾 User Learning
- Save your preferences (user_histories/)
- Load previous settings
- System adapts based on your ratings

## Example Workflow

1. **Set Preferences**
   - Genre: Pop
   - Mood: Happy
   - Energy: 0.85
   - Click "Save Profile"

2. **Generate Recommendations**
   - Adjust slider to 5 songs
   - Click "Generate Recommendations"

3. **Explore & Rate**
   - Read explanations by clicking expanders
   - Rate songs using the star rating
   - Watch metrics update

4. **Check Quality**
   - Click "Validate Recommendations"
   - View bias report
   - Check average scores and confidence

5. **View Analytics**
   - Click "Show Preference Analytics"
   - See your rating history
   - View genre bias tracking

## Troubleshooting

### Issue: "Module not found: streamlit"
**Solution**: Run `pip install -r requirements.txt`

### Issue: "No such file: data.csv"
**Solution**: Make sure you're in the `applied-ai-system-project` directory

### Issue: Tests won't run
**Solution**: Ensure pytest is installed: `pip install pytest`

### Issue: Can't connect to Streamlit app
**Solution**: The app runs on `http://localhost:8501` by default. Try:
- Close any existing Streamlit apps
- Try a different port: `streamlit run app.py --server.port 8502`

## File Descriptions

| File | Purpose |
|------|---------|
| `app.py` | Streamlit UI with all interactive features |
| `recommender.py` | Core recommendation engine with AI features |
| `test_recommender.py` | Test suite (11 tests, all passing) |
| `data.csv` | Song database (18 songs with features) |
| `requirements.txt` | Python package dependencies |
| `diagrams/architecture.mmd` | System architecture diagram |
| `README.md` | Full project documentation |
| `user_histories/` | Stores user preferences (auto-created) |

## Performance Expectations

- **Song Loading**: <100ms
- **Recommendation Generation**: <200ms
- **Validation Report**: <300ms
- **App Response**: <1 second per action

## Next Steps

1. ✅ Run the app and explore
2. ✅ Generate some recommendations
3. ✅ Try different user preferences
4. ✅ Check the validation and analytics
5. ✅ Run the full test suite
6. ✅ Read the architecture diagram

## Support

For issues or questions:
1. Check the README.md for detailed feature explanations
2. Read test_recommender.py to see usage examples
3. Review the architecture diagram (diagrams/architecture.mmd)

---

**Happy exploring! 🎵**
