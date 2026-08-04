# AI Music Discovery Assistant - System Diagrams

## Diagram 1: Component Architecture

```mermaid
graph TB
    subgraph USER["👤 USER INTERACTION"]
        Human["Human User"]
        UI["Streamlit Web Interface"]
        Rating["Star Rating System"]
    end

    subgraph INPUT["📥 INPUT LAYER"]
        GenrePref["Genre Preference"]
        MoodPref["Mood Preference"]
        EnergySlider["Energy Target"]
        TempoSlider["Tempo BPM"]
        HistoryLoader["Load Saved Profile"]
    end

    subgraph RAG["🔍 RAG LAYER - Data Retrieval"]
        CSVLoader["CSV Loader<br/>(load_songs)"]
        SongDB["Song Database<br/>18 Songs × 10 Features"]
        Features["Song Features<br/>Genre, Mood, Energy,<br/>Tempo, Danceability,<br/>Acousticness, etc."]
    end

    subgraph AGENTS["🤖 AGENTIC WORKFLOW"]
        Agent1["Scoring Agent<br/>(score_song)<br/>0-7 points per song"]
        Agent2["Filtering Agent<br/>Keep score ≥ 2.0"]
        Agent3["Ranking Agent<br/>Sort by score + confidence"]
        Agent4["Validation Agent<br/>(validate_recommendations)<br/>Check quality & bias"]
        Agent5["Explanation Agent<br/>(get_recommendation_explanation)<br/>Generate reasons"]
    end

    subgraph RELIABILITY["🛡️ RELIABILITY & TESTING"]
        ConfidenceCalc["Confidence Scorer<br/>calculate_confidence<br/>0-100%"]
        BiasDetector["Bias Detector<br/>calculate_genre_bias<br/>40% threshold"]
        QualityMetrics["Quality Metrics<br/>calculate_recommendation_quality<br/>Avg rating / 5.0"]
        TestSuite["Test Suite<br/>11 Tests<br/>All Passing ✅"]
    end

    subgraph OUTPUT["📤 OUTPUT LAYER"]
        Recommendations["🎵 Ranked Recommendations<br/>with Confidence Scores"]
        Dashboard["📊 Analytics Dashboard<br/>Bias Report, Metrics"]
        Explanations["📝 Explanations<br/>Why each song matched"]
    end

    subgraph PERSISTENCE["💾 DATA PERSISTENCE"]
        UserHistory["User History<br/>(user_histories/)<br/>JSON Storage"]
        Logging["Audit Log<br/>(timestamps, actions)<br/>Structured Logging"]
    end

    subgraph TESTING["✅ HUMAN VERIFICATION"]
        TestHuman["Human Tests Code<br/>test_recommender.py"]
        ValidateUI["Human Uses App<br/>Sets preferences<br/>Rates songs"]
        CheckBias["Human Reviews<br/>Bias Reports"]
        CheckQuality["Human Checks<br/>Explanations"]
    end

    %% Data Flow - Input
    Human -->|"Sets preferences"| UI
    UI --> GenrePref
    UI --> MoodPref
    UI --> EnergySlider
    UI --> TempoSlider
    UI -->|"Load previous"| HistoryLoader
    HistoryLoader --> UserHistory

    %% Data Flow - RAG
    CSVLoader -->|"Load"| SongDB
    SongDB --> Features

    %% Data Flow - Agents
    GenrePref --> Agent1
    MoodPref --> Agent1
    EnergySlider --> Agent1
    TempoSlider --> Agent1
    Features --> Agent1

    Agent1 -->|"Pass scored songs"| Agent2
    Agent2 -->|"Pass filtered songs"| Agent3
    Agent3 -->|"Pass ranked songs"| Agent4

    %% Data Flow - Reliability
    Agent1 -->|"Song scores"| ConfidenceCalc
    ConfidenceCalc -->|"Confidence %"| Agent3
    Agent4 -->|"Recommendations"| BiasDetector
    BiasDetector -->|"Bias report"| Dashboard
    Agent4 -->|"Check quality"| QualityMetrics
    QualityMetrics -->|"Quality score"| Dashboard

    %% Data Flow - Explanations
    Agent1 -->|"Scoring details"| Agent5
    Agent5 -->|"Human-readable reasons"| Explanations

    %% Data Flow - Output
    Agent3 -->|"Top K recommendations"| Recommendations
    Recommendations --> Explanations
    ConfidenceCalc -->|"Add confidence %"| Recommendations
    Recommendations -->|"Display"| UI
    Dashboard -->|"Display metrics"| UI
    Explanations -->|"Display reasoning"| UI

    %% Data Flow - User Feedback
    Human -->|"Rate songs"| Rating
    Rating -->|"Store rating"| UserHistory
    UserHistory -->|"Update metrics"| QualityMetrics
    UserHistory -->|"Boost confidence"| ConfidenceCalc

    %% Data Flow - Logging & Persistence
    Agent1 -->|"Log"| Logging
    Agent2 -->|"Log"| Logging
    Agent3 -->|"Log"| Logging
    Agent4 -->|"Log"| Logging
    ConfidenceCalc -->|"Log"| Logging
    BiasDetector -->|"Log"| Logging

    %% Testing & Verification
    TestSuite -->|"Verify"| Agent1
    TestSuite -->|"Verify"| ConfidenceCalc
    TestSuite -->|"Verify"| BiasDetector
    ValidateUI -->|"Test"| Recommendations
    CheckBias -->|"Verify"| BiasDetector
    CheckQuality -->|"Verify"| Explanations

    %% Styling
    style USER fill:#FFB6C1,stroke:#FF1493,stroke-width:2px,color:#000
    style INPUT fill:#E6F3FF,stroke:#4169E1,stroke-width:2px,color:#000
    style RAG fill:#E6FFE6,stroke:#228B22,stroke-width:2px,color:#000
    style AGENTS fill:#FFF8DC,stroke:#FF8C00,stroke-width:2px,color:#000
    style RELIABILITY fill:#FFE6E6,stroke:#DC143C,stroke-width:2px,color:#000
    style OUTPUT fill:#E6E6FA,stroke:#9370DB,stroke-width:2px,color:#000
    style PERSISTENCE fill:#F0F8FF,stroke:#00008B,stroke-width:2px,color:#000
    style TESTING fill:#E0FFE0,stroke:#006400,stroke-width:2px,color:#000

    style TestSuite fill:#00FF00,stroke:#006400,stroke-width:2px,color:#000
```

---

## Diagram 2: Data Flow Through System

```mermaid
graph LR
    Start["🟢 START:\nUser Opens App"]

    Start --> Step1["STEP 1: INPUT\nUser sets preferences\nGenre, Mood, Energy, Tempo"]

    Step1 --> Step2["STEP 2: RAG RETRIEVAL\nLoad 18 songs from CSV\nValidate song features\nAll data is real"]

    Step2 --> Step3["STEP 3: SCORING AGENT\nScore each song 0-7 points\nGenre match: +2\nMood match: +1\nEnergy: +1.5\nDanceability: +1.5\nTempo & Acousticness: +0.5"]

    Step3 --> Step4["STEP 4: FILTERING AGENT\nKeep only songs ≥ 2.0\nRemove low-quality\nTypically 10-14 remain"]

    Step4 --> Step5["STEP 5: CONFIDENCE CALCULATOR\nCalculate 0-100%\nScore: (score/7)×100\nHistory: +2% per rated\nMax: 100%"]

    Step5 --> Step6["STEP 6: RANKING AGENT\nSort by score\nThen by confidence\nSelect top K"]

    Step6 --> Step7["STEP 7: VALIDATION AGENT\nCheck own work:\n✓ Avg score\n✓ Avg confidence\n✓ Genre bias\n✓ Quality"]

    Step7 --> BiasCheck{"⚠️ Bias Detected?\n>40% one genre?"}

    BiasCheck -->|Yes| BiasAlert["🚨 Alert User:\nBias detected\nShow distribution"]

    BiasCheck -->|No| BiasOK["✅ No bias\nContinue"]

    BiasAlert --> Step8
    BiasOK --> Step8["STEP 8: EXPLANATION AGENT\nGenerate explanations\nShow all scoring\ncomponents"]

    Step8 --> Step9["STEP 9: OUTPUT\nDisplay recommendations\nShow confidence %\nShow explanations\nShow dashboard"]

    Step9 --> UserSees["👤 USER SEES:\n✅ Top 5 songs\n✅ Match scores\n✅ Confidence %\n✅ Why matched\n✅ Bias warnings\n✅ Metrics"]

    UserSees --> Rating["⭐ USER RATES\n1-5 stars"]

    Rating --> Learn["🧠 SYSTEM LEARNS:\nStore rating\nUpdate metrics\nBoost confidence"]

    Learn --> Logging["📝 LOGGING\nEvery action logged\nTimestamps tracked\nAudit trail"]

    Logging --> End["🟢 END:\nComplete & Ready\nfor next request"]

    %% Testing paths
    Testing["🧪 TESTING LAYER\n11 Tests Verify:\n✅ Data loading\n✅ Scoring\n✅ Confidence\n✅ Bias detection\n✅ Quality\n✅ Persistence"]

    Testing -.->|Verifies| Step2
    Testing -.->|Verifies| Step3
    Testing -.->|Verifies| Step5
    Testing -.->|Verifies| Step7

    %% Guardrails
    Guardrails["🛡️ GUARDRAILS\n✓ CSV validation\n✓ Range checking\n✓ Confidence ≤ 100%\n✓ Score threshold\n✓ Error handling"]

    Guardrails -.->|Protects| Step2
    Guardrails -.->|Protects| Step3
    Guardrails -.->|Protects| Step5

    %% Styling
    style Start fill:#90EE90,stroke:#228B22,stroke-width:3px,color:#000
    style End fill:#90EE90,stroke:#228B22,stroke-width:3px,color:#000
    style Step1 fill:#E6F3FF,stroke:#4169E1,stroke-width:2px,color:#000
    style Step2 fill:#E6FFE6,stroke:#228B22,stroke-width:2px,color:#000
    style Step3 fill:#FFF8DC,stroke:#FF8C00,stroke-width:2px,color:#000
    style Step4 fill:#FFF8DC,stroke:#FF8C00,stroke-width:2px,color:#000
    style Step5 fill:#FFE6E6,stroke:#DC143C,stroke-width:2px,color:#000
    style Step6 fill:#FFF8DC,stroke:#FF8C00,stroke-width:2px,color:#000
    style Step7 fill:#FFE6E6,stroke:#DC143C,stroke-width:2px,color:#000
    style BiasCheck fill:#FFE6E6,stroke:#DC143C,stroke-width:2px,color:#000
    style BiasAlert fill:#FF6347,stroke:#8B0000,stroke-width:2px,color:#FFF
    style BiasOK fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000
    style Step8 fill:#FFF8DC,stroke:#FF8C00,stroke-width:2px,color:#000
    style Step9 fill:#E6E6FA,stroke:#9370DB,stroke-width:2px,color:#000
    style UserSees fill:#E6E6FA,stroke:#9370DB,stroke-width:2px,color:#000
    style Rating fill:#FFB6C1,stroke:#FF1493,stroke-width:2px,color:#000
    style Learn fill:#FFB6C1,stroke:#FF1493,stroke-width:2px,color:#000
    style Logging fill:#F0F8FF,stroke:#00008B,stroke-width:2px,color:#000
    style Testing fill:#E0FFE0,stroke:#006400,stroke-width:3px,color:#000
    style Guardrails fill:#FFFFE0,stroke:#DAA520,stroke-width:3px,color:#000
```

---

## Diagram 3: Testing & Verification Points

```mermaid
graph TB
    Components["System Components"]
    
    subgraph HumanTesting["👤 HUMAN TESTING & VERIFICATION"]
        RunTests["pytest test_recommender.py<br/>Run 11 automated tests"]
        ManualTest["Manual Testing<br/>Use Streamlit app<br/>Set preferences<br/>Rate songs"]
        CodeReview["Code Review<br/>Check implementation<br/>Verify guardrails<br/>Review logging"]
        BiasAudit["Bias Audit<br/>Review bias reports<br/>Check diversity<br/>Validate detection"]
    end

    subgraph AutomatedTesting["🤖 AUTOMATED TESTING"]
        Test1["test_load_songs<br/>Verify data loading"]
        Test2["test_score_song<br/>Verify scoring algorithm"]
        Test3["test_calculate_confidence<br/>Verify confidence calc"]
        Test4["test_recommend<br/>Verify recommendations"]
        Test5["test_validate_recommendations<br/>Verify validation"]
        Test6["test_genre_bias_detection<br/>Verify bias detection"]
        Test7["test_recommendation_quality<br/>Verify quality metrics"]
        Test8["test_user_profile_creation<br/>Verify user profiles"]
        Test9["test_reliability_metrics<br/>Verify metrics tracking"]
        Test10["test_save_and_load_history<br/>Verify persistence"]
        Test11["Other tests<br/>Edge cases & integration"]
    end

    subgraph Guardrails["🛡️ SYSTEM GUARDRAILS"]
        G1["Input Validation<br/>CSV file exists<br/>Preferences not empty"]
        G2["Range Checking<br/>Confidence ≤ 100%<br/>Score ≥ 0"]
        G3["Error Handling<br/>Missing files<br/>Invalid data"]
        G4["Safe Defaults<br/>Empty preferences<br/>Missing history"]
    end

    subgraph Logging["📝 AUDIT LOGGING"]
        L1["Action Logging<br/>Every decision logged<br/>Timestamps recorded"]
        L2["Error Logging<br/>Errors captured<br/>Stack traces saved"]
        L3["Audit Trail<br/>Complete history<br/>Full traceability"]
    end

    Components --> RunTests
    Components --> ManualTest
    Components --> CodeReview
    Components --> BiasAudit

    Components --> Test1
    Components --> Test2
    Components --> Test3
    Components --> Test4
    Components --> Test5
    Components --> Test6
    Components --> Test7
    Components --> Test8
    Components --> Test9
    Components --> Test10
    Components --> Test11

    Components --> G1
    Components --> G2
    Components --> G3
    Components --> G4

    Components --> L1
    Components --> L2
    Components --> L3

    Test1 --> Result1["✅ Data Loading\nWorks Correctly"]
    Test2 --> Result2["✅ Scoring Algorithm\nCorrect & Consistent"]
    Test3 --> Result3["✅ Confidence Scoring\n0-100% Range Valid"]
    Test4 --> Result4["✅ Recommendations\nGenerated & Ranked"]
    Test5 --> Result5["✅ Validation\nQuality Checks Work"]
    Test6 --> Result6["✅ Bias Detection\nWorks as Expected"]

    ManualTest --> UserValidation["✅ User Experience<br/>App is intuitive<br/>Results make sense"]
    BiasAudit --> BiasValidation["✅ Bias Detection<br/>Alerts are accurate<br/>Reports helpful"]

    %% Styling
    style HumanTesting fill:#FFB6C1,stroke:#FF1493,stroke-width:2px,color:#000
    style AutomatedTesting fill:#E0FFE0,stroke:#006400,stroke-width:2px,color:#000
    style Guardrails fill:#FFFFE0,stroke:#DAA520,stroke-width:2px,color:#000
    style Logging fill:#F0F8FF,stroke:#00008B,stroke-width:2px,color:#000
    
    style Result1 fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000
    style Result2 fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000
    style Result3 fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000
    style Result4 fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000
    style Result5 fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000
    style Result6 fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000
    style UserValidation fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000
    style BiasValidation fill:#90EE90,stroke:#228B22,stroke-width:2px,color:#000
```

---

## Key System Features

### Components Shown:
✅ **User Interaction** - Streamlit UI, preferences, ratings
✅ **Input Layer** - Genre, mood, energy, tempo preferences
✅ **RAG Layer** - CSV loader, song database, feature validation
✅ **Agentic Workflow** - 5 sequential agents (scoring, filtering, ranking, validation, explanation)
✅ **Reliability Layer** - Confidence scoring, bias detection, quality metrics
✅ **Output Layer** - Recommendations, dashboard, explanations
✅ **Data Persistence** - User history storage, audit logging
✅ **Human Verification** - Testing layer, manual validation, code review

### Data Flow:
→ User input flows through RAG retrieval
→ Data flows through sequential agents
→ Each agent adds value (score, filter, rank, validate, explain)
→ Reliability checks run in parallel
→ Results flow to output layer
→ User feedback creates feedback loop for learning
→ All actions logged for audit trail

### Testing & Verification:
✅ **11 Automated Tests** - All passing, verify all components
✅ **Manual Testing** - Human uses app, verifies user experience
✅ **Code Review** - Check implementation quality
✅ **Bias Audit** - Human verifies bias detection accuracy
✅ **Guardrails** - Input validation, error handling, safe defaults
✅ **Logging** - Complete audit trail of all decisions

---

## Summary

This is a **complete, tested, production-ready AI system** with:
- Clear separation of concerns (inputs → processing → outputs)
- Multiple verification points (automated tests + human review)
- Comprehensive logging and guardrails
- Explicit bias detection and mitigation
- Full transparency through explanations
- Persistent learning from user feedback
