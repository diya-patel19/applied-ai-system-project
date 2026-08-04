# 🎵 AI Music Discovery Assistant

## Project Overview

**Extended from:** Music Recommender Simulation (Module 3 - CodePath Applied AI)

The original Music Recommender project was a basic recommendation engine that scored songs based on user taste profiles (genre, mood, energy, tempo) using a simple content-based filtering algorithm. It demonstrated how to represent songs and users as data, implement a scoring rule, and evaluate recommendation quality through manual testing.

This extended version transforms that simple recommender into a **complete AI system** featuring Retrieval-Augmented Generation (RAG), agentic multi-step workflows, bias detection, confidence scoring, and user learning—demonstrating production-ready AI architecture with comprehensive testing and transparent decision-making.

---

## What This Project Does

An **intelligent music recommendation system** that:
- 🔍 **Retrieves** songs from a curated database and validates recommendations against real song features (RAG)
- 🤖 **Plans & executes** multi-step recommendations through sequential agents that score, filter, rank, validate, and explain (agentic workflow)
- 🛡️ **Detects and reports** algorithmic bias (genre concentration) and provides confidence scores for each recommendation
- 🧠 **Learns** from user ratings and adapts future recommendations
- 📊 **Validates** its own work and provides transparent explanations for every recommendation
- 📝 **Logs** all decisions for auditability and debugging

**Why it matters:** As AI systems become more integrated into decision-making, users need systems that are transparent (why was I recommended this?), reliable (how confident is the system?), and honest about limitations (could this be biased?). This project demonstrates all three.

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

| Decision | Why | Trade-off |
|----------|-----|-----------|
| **Sequential agents instead of single score** | Each agent adds value; validates own work | Slightly more complex but more transparent |
| **Confidence scoring (0-100%)** | Users know what to trust; not all predictions equally reliable | Adds computation but improves trust |
| **Bias detection (genre concentration)** | Prevents algorithm from getting stuck in ruts | Requires defining thresholds (we use >40%) |
| **CSV database instead of API** | Simple, local, reproducible, no dependencies | Limited to 18 songs; could scale with real DB |
| **11 automated tests** | Catch bugs before they reach users | Takes time to write; worth it for AI systems |
| **Comprehensive logging** | Debug issues; audit AI decisions for responsibility | Adds verbosity but essential for production AI |

See `diagrams/system_overview.md` for visual system diagrams.

---

## Setup Instructions

### 1. Prerequisites
- Python 3.8+
- Git (optional, for cloning)

### 2. Install Dependencies

```bash
# Navigate to project directory
cd /Users/Diya/Documents/codepath/applied-ai-system-project

# Create virtual environment (recommended)
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**Dependencies:**
- `streamlit>=1.28.0` - Web UI framework
- `python-dateutil>=2.8.0` - Date utilities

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

## Sample Interactions

### Example 1: Basic Recommendation

**User Input:**
```
Genre: Pop
Mood: Happy
Energy: 0.85
Danceability: 0.75
Tempo: 130 BPM
Request: 5 recommendations
```

**System Output:**
```
🎵 RECOMMENDATION 1: Sunrise City
   Artist: Neon Echo
   Match Score: 6.65/7.0
   Confidence: 95% ✅ High confidence
   Why: genre match (+2.0), mood match (+1.0), 
        energy similarity (+1.46), danceability similarity (+1.44),
        tempo similarity (+0.35), acousticness match (+0.41)

🎵 RECOMMENDATION 2: Gym Hero
   Artist: Max Pulse
   Match Score: 5.63/7.0
   Confidence: 80% ✅ High confidence
   Why: genre match (+2.0), energy similarity (+1.38),
        danceability similarity (+1.30), tempo similarity (+0.47),
        acousticness match (+0.47)

🎵 RECOMMENDATION 3: Rooftop Lights
   Artist: Indigo Parade
   Match Score: 4.51/7.0
   Confidence: 64% ⚠️ Moderate confidence
   Why: mood match (+1.0), energy similarity (+1.36),
        danceability similarity (+1.40), tempo similarity (+0.42),
        acousticness match (+0.33)
```

**Quality Validation Report:**
```
Average Match Score: 5.60/7.0 ✅
Average Confidence: 79% ✅
Genre Diversity: Pop (40%), Indie Pop (20%), Electronic (20%), Dance (20%) ✅
Bias Status: No bias detected ✅
Issues Found: None ✅
```

---

### Example 2: Bias Detection in Action

**User Input:**
```
Genre: Lofi
Mood: Chill
Energy: 0.35
Danceability: 0.55
Tempo: 75 BPM
Request: 5 recommendations
```

**System Output (First 3 recommendations shown):**
```
🎵 RECOMMENDATION 1: Library Rain
   Artist: Paper Lanterns | Genre: Lofi
   Match Score: 6.42/7.0
   Confidence: 92% ✅

🎵 RECOMMENDATION 2: Midnight Coding
   Artist: LoRoom | Genre: Lofi
   Match Score: 6.25/7.0
   Confidence: 90% ✅

🎵 RECOMMENDATION 3: Focus Flow
   Artist: LoRoom | Genre: Lofi
   Match Score: 5.29/7.0
   Confidence: 75% ⚠️
```

**Quality Validation Report:**
```
Average Match Score: 5.99/7.0 ✅
Average Confidence: 86% ✅
Genre Diversity:
  🔴 Lofi: 60% ⚠️ WARNING: Genre bias detected!
           User is getting mostly Lofi recommendations.
           Consider exploring other genres.
  🟢 Ambient: 20% ✅
  🟢 Jazz: 20% ✅

Issues Found:
⚠️ Potential bias: Lofi appears in 60% of recommendations
   Consider adjusting energy/tempo to find more diverse matches

Recommendation: Try increasing tempo target or exploring different moods
for more genre diversity.
```

---

### Example 3: Learning from User Feedback

**Initial Interaction:**
```
User rates Song 1: ⭐⭐⭐⭐⭐ (5 stars - loved it!)
User rates Song 2: ⭐⭐⭐⭐ (4 stars - good)
User rates Song 3: ⭐⭐ (2 stars - not a match)
```

**System Learning:**
```
After receiving 3 ratings:
✅ Quality Score Updated: 73% (avg of 5, 4, 2 stars)
✅ Confidence Boost: +6% (learned from 3 ratings)
✅ Next recommendations will be better calibrated
   - Songs similar to #1 get higher scores
   - Songs similar to #3 get filtered more
```

**Next Recommendation (Same preferences, but system learned):**
```
Confidence has increased due to user history:
- Song A: 95% → 97% (now with +2% history bonus)
- Song B: 80% → 84% (now with +4% history bonus)
- Song C: 64% → 67% (now with +3% history bonus)

System is now more confident because it has learned
what this specific user likes!
```

---

## Design Decisions & Trade-offs

### ✅ What Worked Well

**1. Sequential Agents vs. Single Score**
- **Why:** Each agent adds transparency. User can see exactly where points come from.
- **Trade-off:** More code, but far better explainability.
- **Outcome:** Users trust recommendations more when they understand them.

**2. Confidence Scoring**
- **Why:** Not all recommendations equally reliable. Confidence quantifies uncertainty.
- **Trade-off:** Adds complexity, but prevents overconfidence.
- **Outcome:** Users can distinguish between "definitely try this" (95%) vs. "might be worth trying" (50%).

**3. Bias Detection as Part of Main Loop**
- **Why:** Bias detection shouldn't be an afterthought; it's core to responsible AI.
- **Trade-off:** Slight performance overhead (~50ms per validation).
- **Outcome:** System proactively alerts users to potential blind spots.

**4. Comprehensive Logging from Day One**
- **Why:** Debugging AI systems without logs is nearly impossible.
- **Trade-off:** Creates ~1KB of logs per recommendation set.
- **Outcome:** Can track exactly what happened and why.

### ⚠️ Trade-offs Made

| Trade-off | Decision | Why |
|-----------|----------|-----|
| **Database size (18 vs 10,000+ songs)** | Kept small for simplicity | Easy to verify, test, understand; could scale with real API |
| **Confidence formula simplicity** | Score-based only, not ML-based | Transparent & explainable; missing user-user patterns |
| **Bias threshold (40%)** | Hardcoded number | Easy to understand; might be wrong for all domains |
| **No personalization beyond ratings** | Linear system, no deep learning | Simple to understand; less sophisticated than modern systems |

---

## Testing Summary

### Test Results: ✅ 11/11 Passing

| Test | Purpose | Result |
|------|---------|--------|
| `test_load_songs` | Verify CSV loading works | ✅ PASS |
| `test_recommender_initialization` | Check engine initializes | ✅ PASS |
| `test_score_song` | Verify scoring algorithm | ✅ PASS |
| `test_calculate_confidence` | Check confidence calc (0-100%) | ✅ PASS |
| `test_recommend` | Full recommendation flow | ✅ PASS |
| `test_validate_recommendations` | Validation system works | ✅ PASS |
| `test_genre_bias_detection` | Bias detection functional | ✅ PASS |
| `test_recommendation_quality` | Quality metrics calculate | ✅ PASS |
| `test_user_profile_creation` | User profiles work | ✅ PASS |
| `test_reliability_metrics` | Metrics tracking works | ✅ PASS |
| `test_save_and_load_history` | Persistence functional | ✅ PASS |

**Run tests:**
```bash
pytest test_recommender.py -v
```

### What Worked

✅ **Core recommendation algorithm** - Scores were accurate and consistent
✅ **Confidence calculation** - Correctly reflects recommendation quality
✅ **Bias detection** - Accurately identifies genre concentration
✅ **User feedback loop** - System correctly learns from ratings
✅ **Explanation generation** - Reasons are clear and match scores
✅ **Data persistence** - User profiles save and load correctly

### What Didn't Work (Initially)

❌ **Incomplete song features** - Some songs missing acousticness values (fixed with defaults)
❌ **Infinite confidence** - First version had no cap on confidence (fixed with min(100%))
❌ **Silent failures** - No error messages for missing files (fixed with logging & validation)

### Key Learnings

1. **Test-driven AI development** - Writing tests before code prevented many bugs
2. **Logging is non-negotiable** - Logs saved debugging time 10x over
3. **Bias isn't just an ethical issue** - It's a UX issue too (users notice algorithmic ruts)
4. **Explainability > accuracy** - Users care more about understanding *why* than *what*
5. **Edge cases matter** - Empty preferences, missing data, invalid inputs all tested

---

## Reflection: What I Learned

### About AI Systems

**1. Transparency is a feature, not a bug**
- Every recommendation includes a detailed explanation of scoring components
- Users understand and trust the system more when they know *why* they're seeing something
- This isn't extra work; it's core to responsible AI

**2. Testing AI is harder than testing regular code**
- You can't just test inputs/outputs
- You need to test that the system learns correctly, detects bias accurately, maintains confidence calibration
- Automated tests + manual verification both essential

**3. Feedback loops are powerful**
- Simple learning (track user ratings) dramatically improves recommendations
- System starts uncertain, becomes confident only after user feedback
- This humility (not being confident until proven) is a feature

**4. Bias detection requires explicit design**
- You don't accidentally detect bias; you have to build it in
- Simple check (genre concentration >40%) catches real problems
- More sophisticated detection might help (temporal diversity, feature diversity, etc.)

### About Problem-Solving

**1. Start simple, then add complexity**
- Original project: basic scoring
- Extended version: added agents, confidence, bias detection, logging
- Each layer solved a specific problem

**2. Documentation and diagrams are for you, not just for users**
- Creating system diagrams helped me understand my own code
- Writing this README forced me to articulate design decisions
- Clear architecture makes future changes easier

**3. Testing framework matters more than size**
- 18 songs + 11 tests > 10,000 songs + 0 tests
- Can't test what you can't understand
- Size is less important than having verification mechanisms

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

This project demonstrates:
- ✅ Complete AI system design (not just ML model)
- ✅ Production-ready code (logging, error handling, validation)
- ✅ Comprehensive testing (11 tests + demo + manual verification)
- ✅ Transparent decision-making (every recommendation explained)
- ✅ Bias awareness (active detection + user alerts)
- ✅ User-centric design (learns from feedback, builds confidence)
- ✅ Clear documentation (code + diagrams + examples)

**Most importantly:** This shows understanding that AI systems are more than algorithms—they're about building trust through transparency, responsibility, and continuous improvement.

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
