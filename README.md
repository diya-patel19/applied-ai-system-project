# 🎵 AI Music Discovery Assistant

## Project Overview

**Extended from:** Music Recommender Simulation (Module 3 - CodePath Applied AI)

This project transforms a basic recommender into a complete AI system with RAG, agentic workflows, bias detection, confidence scoring, and user learning. It demonstrates production-ready AI architecture with comprehensive testing and transparent decision-making.

---

## What This Project Does
Title: AI Music Discovery Assistant

An **intelligent music recommendation system** with:
- **RAG:** Retrieves songs from database and validates recommendations
- **Agentic Workflow:** Multi-step process (score → filter → rank → validate → explain)
- **Bias Detection:** Identifies genre concentration and alerts users
- **User Learning:** Improves from ratings with confidence scoring (0-100%)
- **Validation:** Quality checks and transparency for every recommendation
- **Logging:** Full audit trail for debugging

---

## Architecture Overview

The system has **8 layers** working together:

```
User Input (preferences, ratings)
    ↓
Input Processing (genre, mood, energy, tempo)
    ↓
RAG Retrieval (load songs from CSV, validate features)
    ↓
Agentic Workflow (5 sequential agents)
  1. Scoring Agent: Score each song 0-7 points
  2. Filtering Agent: Keep scores ≥ 2.0
  3. Ranking Agent: Sort by quality + confidence
  4. Validation Agent: Check bias & quality
  5. Explanation Agent: Generate reasons
    ↓
Reliability Checks (confidence 0-100%, bias detection, quality metrics)
    ↓
Output (recommendations with confidence, explanations, dashboard)
    ↓
User Feedback (ratings → learning loop)
    ↓
Logging (audit trail of all decisions)
```

**Key Design Decisions:**
- Sequential agents → transparent (see scoring breakdown)
- Confidence scoring → users know what to trust
- Bias detection → prevents algorithmic echo chambers
- CSV database → simple & reproducible (18 songs)
- 11 tests + logging → production-ready quality

---

## Setup Instructions

1. Navigate to project directory

2. Create virtual environment (recommended)
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt


### 3. Run the Application

**Interactive Web App:**
```bash
streamlit run app.py
```
Opens in browser at `http://localhost:8501`

**Command-Line Demo:**
```bash
python3 demo.py
```
Shows all AI features in action (~30 seconds)

**Run Tests:**
```bash
pytest test_recommender.py -v
```
Verify all 11 tests pass

### 4. File Structure

```
├── app.py                    # Streamlit web UI
├── recommender.py            # Core recommendation engine
├── test_recommender.py       # 11 comprehensive tests
├── demo.py                   # Interactive demo
├── data.csv                  # 18 songs database
├── requirements.txt          # Python dependencies
└── diagrams/
    ├── system_overview.md    # System diagrams (Mermaid)
    └── architecture.mmd      # Architecture diagram
```

---

## Sample Interaction

**User:** Pop + Happy mood, Energy 0.85, Tempo 130 BPM → Request 5 recommendations

**System Output:**
```
1. Sunrise City (Neon Echo) — 6.65/7.0 | 95% confidence
   Why: genre match, mood match, energy & danceability similarity

2. Gym Hero (Max Pulse) — 5.63/7.0 | 80% confidence
   Why: genre match, energy similarity

3. Rooftop Lights (Indigo Parade) — 4.51/7.0 | 64% confidence
   Why: mood match, energy & danceability similarity

Validation: No bias detected. Genre diversity: Pop (40%), Indie Pop (20%), Electronic (20%), Dance (20%)
```

**When user rates songs:**
- System tracks ratings (learn from feedback)
- Quality score updates: 73% (avg of user ratings)
- Confidence boosts: +2% per rated song (max +20%)

---

## What Worked Well

✅ **Sequential agents** — transparent scoring (users see where points come from)
✅ **Confidence scoring** — users know what to trust (95% vs. 50%)
✅ **Bias detection** — proactive alerts about genre concentration
✅ **Comprehensive logging** — easy debugging & auditability
✅ **User learning** — system improves with feedback

---

## Testing

**Test Results: ✅ 11/11 Passing**

All core features verified:
- CSV loading & data validation
- Scoring algorithm & confidence calculation (0-100%)
- Recommendations & ranking
- Bias detection & validation
- User learning & persistence
- Error handling & edge cases

**Run tests:**
```bash
pytest test_recommender.py -v
```

**Key learnings:**
- Test-driven development prevents bugs in AI systems
- Logging is essential for debugging
- Explainability matters more than accuracy
- Edge cases (missing data, invalid input) must be tested

---

## Reflection

**On AI systems:**
- Transparency builds trust — explanations matter more than accuracy
- Testing AI is harder than testing regular code — need confidence calibration + bias verification
- Feedback loops are powerful — simple learning (ratings) dramatically improves systems
- Bias detection requires explicit design — doesn't happen by accident

**On problem-solving:**
- Start simple, add complexity incrementally
- Documentation & diagrams help you understand your own code
- 18 songs + 11 tests > 10,000 songs + 0 tests (quality > scale)

---

## Project Metrics

| Metric | Value |
|--------|-------|
| **Lines of code** | 1,000+ |
| **Test coverage** | 11 tests, all passing |
| **Components** | 8 layers, 25+ components |
| **Documentation** | 4 comprehensive guides |
| **Time to run full suite** | <1 second |
| **Songs in database** | 18 (curated, verified) |
| **Max recommendation latency** | <500ms |

---

## Running Locally

```bash
# Quick start (one command)
pip install -r requirements.txt && streamlit run app.py

# Or step by step
pip install -r requirements.txt     # Install dependencies
streamlit run app.py                # Launch app
# App opens at http://localhost:8501

# Alternative: See demo
python3 demo.py

# Or: Run tests
pytest test_recommender.py -v
```

---

## Files You Care About

- **`app.py`** - Main Streamlit application (where users interact)
- **`recommender.py`** - Core AI engine (all the algorithms)
- **`test_recommender.py`** - Tests (11 of them, all passing)
- **`data.csv`** - Song database
- **`diagrams/system_overview.md`** - Visual system architecture
- **`requirements.txt`** - Dependencies

---

## Design Philosophy

This project embodies three principles:

1. **Transparency** - Users see exactly why they got each recommendation
2. **Responsibility** - System actively detects and reports bias
3. **Simplicity** - Code is clean and understandable (easy to modify, extend, audit)

These aren't "nice to have" features; they're core to building AI systems that users can trust.

---

## For Employers/Reviewers

This demonstrates:
- ✅ Complete AI system design (not just an ML model)
- ✅ Production-ready code (logging, error handling, validation)
- ✅ Comprehensive testing (11 tests, all passing)
- ✅ Transparent decision-making (every recommendation explained)
- ✅ Active bias detection & user alerts
- ✅ User-centric learning loop
- ✅ Clear documentation (diagrams + examples)

**Key insight:** AI systems need transparency, responsibility, and continuous improvement—not just algorithms.

---

## Next Steps (Future Extensions)

- 🎵 Real music API integration (Spotify, Apple Music)
- 🧠 Collaborative filtering (what similar users liked)
- 📊 A/B testing framework (test recommendation algorithms)
- 🎯 Fine-tuning for specific genres
- 📱 Mobile app version
- ☁️ Cloud deployment

---

**Built with Python, Streamlit, and a commitment to responsible AI.**
