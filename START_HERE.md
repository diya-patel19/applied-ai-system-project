# 🎵 START HERE - AI Music Discovery Assistant

Welcome! You've got a complete AI system ready to go. Here's how to jump in.

## ⚡ 30-Second Quick Start

```bash
cd /Users/Diya/Documents/codepath/applied-ai-system-project
pip install -r requirements.txt
streamlit run app.py
```

That's it! The app will open in your browser.

---

## 🎯 What You Have

A complete **AI Music Discovery Assistant** with:
- ✅ **RAG** - Retrieves songs from a database
- ✅ **Agentic Workflow** - Multi-step recommendation logic
- ✅ **Bias Detection** - Catches algorithmic bias
- ✅ **Confidence Scoring** - How much to trust each recommendation
- ✅ **User Learning** - Learns from your ratings
- ✅ **Logging** - Complete audit trail
- ✅ **Testing** - 11 tests, all passing

---

## 🚀 Three Ways to Try It

### Option 1: **Interactive App** (Best for exploration)
```bash
streamlit run app.py
```
- 🎵 Set your music preferences
- 🔍 Generate recommendations
- ⭐ Rate songs to help it learn
- 📊 View metrics & bias reports

### Option 2: **Demo Script** (See all features at once)
```bash
python3 demo.py
```
- Shows RAG, agents, bias detection, confidence scoring, validation, learning, logging
- ~2 minutes, explains everything
- Demonstrates all AI components in action

### Option 3: **Run Tests** (Verify everything works)
```bash
pytest test_recommender.py -v
```
- 11 tests covering all features
- All passing ✅
- Great for understanding the system

---

## 📖 Documentation Map

| Want to... | Read |
|-----------|------|
| **Understand the system** | [README.md](README.md) |
| **Quick setup steps** | [SETUP.md](SETUP.md) |
| **See project status** | [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) |
| **Understand architecture** | [diagrams/architecture.mmd](diagrams/architecture.mmd) |
| **Code examples** | [test_recommender.py](test_recommender.py) |
| **How the demo works** | [demo.py](demo.py) |

---

## 🎮 Using the Streamlit App

### Step 1: Set Your Preferences
In the left sidebar:
- Choose favorite genre (pop, rock, lofi, etc.)
- Choose favorite mood (happy, chill, intense, etc.)
- Set energy level (0-1)
- Set danceability (0-1)
- Set tempo in BPM

### Step 2: Generate Recommendations
- Click "Generate Recommendations"
- Adjust slider for how many songs you want (1-10)

### Step 3: Explore Results
Each recommendation shows:
- 🎵 Song title & artist
- 📊 Match score (0-7)
- 💯 Confidence percentage
- 📝 Click "Why this song?" to see detailed reasoning

### Step 4: Rate & Learn
- Use the star rating below each song
- System learns from your ratings
- Future recommendations improve

### Step 5: Check Quality
- Click "Validate Recommendations" to see:
  - Genre distribution (is it too narrow?)
  - Bias alerts (potential issues)
  - Quality metrics
- Click "Show Preference Analytics" to see:
  - Your rating history
  - Genre patterns

---

## 🧪 Example: Run the Demo

```bash
python3 demo.py
```

You'll see:
1. 18 songs loaded from database (RAG)
2. 5 recommendations generated
3. Confidence scores for each
4. Genre bias analysis
5. Quality validation report
6. Simulated user learning
7. Sample audit logs

Takes ~30 seconds, explains everything.

---

## 🏗️ How the AI System Works

### 1. **You Input Preferences**
```
Genre: Pop
Mood: Happy  
Energy: 0.85
Danceability: 0.75
Tempo: 130 BPM
```

### 2. **RAG Retrieval**
```
System loads 18 songs from data.csv
Validates song features (genre, mood, energy, etc.)
```

### 3. **Agentic Workflow**
```
Step 1: Score each song (0-7 points) ✅
Step 2: Filter songs scoring <2.0 ❌
Step 3: Rank by score + confidence 📊
Step 4: Check for bias 🛡️
Step 5: Generate explanations 📝
```

### 4. **Bias Detection**
```
Pop: 40% 🟢 (OK)
Indie Pop: 20% 🟢 (OK)
Electronic: 20% 🟢 (OK)
Dance: 20% 🟢 (OK)
No bias detected ✅
```

### 5. **Confidence Scoring**
```
Song 1: 95% confidence ✅ (High match)
Song 2: 80% confidence ✅ (Good match)
Song 3: 64% confidence ⚠️ (Moderate)
Song 4: 52% confidence 🤔 (Use with caution)
```

### 6. **User Feedback Loop**
```
You rate Song 1: ⭐⭐⭐⭐⭐ (5 stars)
System learns: "User likes pop+happy+energetic"
Next time: Better recommendations
```

### 7. **Logging**
```
[16:16:53] Loaded 18 songs
[16:16:53] Generated 5 recommendations
[16:16:53] Genre bias OK
[16:16:53] Avg confidence: 68%
[16:16:53] Quality score: 73%
```

---

## ✅ Verification Checklist

After setup, verify everything:

- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Run tests: `pytest test_recommender.py -v` (should see 11 PASSED)
- [ ] Run demo: `python3 demo.py` (should show all features)
- [ ] Start app: `streamlit run app.py` (should open in browser)
- [ ] Set preferences in sidebar
- [ ] Click "Generate Recommendations"
- [ ] See recommendations with confidence scores
- [ ] Rate a song with stars
- [ ] Click "Validate Recommendations" to see bias report
- [ ] Check metrics dashboard

---

## 🎓 Learning Path

### Beginner: Just Want to Use It?
1. Run: `streamlit run app.py`
2. Set your preferences
3. Generate recommendations
4. Rate songs
5. Watch it learn

### Intermediate: Want to Understand It?
1. Run: `python3 demo.py`
2. Read: [README.md](README.md) (How each feature works)
3. Check: [diagrams/architecture.mmd](diagrams/architecture.mmd) (System design)
4. Review: [test_recommender.py](test_recommender.py) (Code examples)

### Advanced: Want to Modify It?
1. Read: [recommender.py](recommender.py) (Core engine)
2. Read: [app.py](app.py) (Streamlit UI)
3. Look at tests to understand interfaces
4. Add new features/songs/algorithms
5. Run tests to verify changes

---

## 🐛 Troubleshooting

### "streamlit not found"
```bash
pip install streamlit
```

### "No such file: data.csv"
Make sure you're in the right directory:
```bash
cd /Users/Diya/Documents/codepath/applied-ai-system-project
```

### "Tests fail"
Make sure pytest is installed:
```bash
pip install pytest
```

### "Port 8501 already in use"
Use a different port:
```bash
streamlit run app.py --server.port 8502
```

---

## 📚 File Reference

| File | Purpose | Read When |
|------|---------|-----------|
| `app.py` | Interactive UI | Want to use the system |
| `recommender.py` | Core AI engine | Want to understand algorithms |
| `test_recommender.py` | Test suite | Want code examples |
| `demo.py` | Full feature demo | Want to see everything at once |
| `data.csv` | Song database | Want to add/modify songs |
| `README.md` | Full documentation | Want detailed explanations |
| `SETUP.md` | Installation guide | Need help installing |
| `PROJECT_SUMMARY.md` | Status report | Want complete project overview |
| `diagrams/architecture.mmd` | System architecture | Want to see system design |

---

## 🎯 Next Steps

Pick one:

**🏃 Fast Track** (5 minutes)
```bash
streamlit run app.py
# Set preferences, generate recommendations, done!
```

**🚀 Complete Demo** (2 minutes)
```bash
python3 demo.py
# See all AI features in action
```

**🧪 Verify Everything** (1 minute)
```bash
pytest test_recommender.py -v
# Confirm all 11 tests pass
```

**📖 Deep Dive** (30 minutes)
1. Read README.md
2. Run demo.py
3. Review architecture diagram
4. Examine test_recommender.py
5. Try the interactive app

---

## 🎵 You're Ready!

Everything is set up and tested. Just run:

```bash
streamlit run app.py
```

Enjoy! 🎵

---

**Questions?** Check:
- README.md - Full documentation
- PROJECT_SUMMARY.md - Project overview
- SETUP.md - Installation help
- demo.py - Code examples

**Issues?** See Troubleshooting section above.
