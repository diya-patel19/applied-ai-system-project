# 📊 System Diagrams - AI Music Discovery Assistant

This document describes all system diagrams and how to view them.

## Available Diagrams

### 1. **System Overview** (Comprehensive)
**File:** `diagrams/system_overview.md`

Contains 3 interactive Mermaid diagrams:

#### Diagram 1a: Component Architecture
Shows all system components and their relationships:
- **User Interaction Layer** - Streamlit UI, user preferences, ratings
- **Input Layer** - Genre, mood, energy, tempo inputs
- **RAG Layer** - CSV song loader, 18-song database, feature validation
- **Agentic Workflow** - 5 sequential agents with data flowing between them
- **Reliability Layer** - Confidence scoring, bias detection, quality metrics
- **Output Layer** - Recommendations, dashboard, explanations
- **Data Persistence** - User history storage, audit logging
- **Testing & Verification** - Human verification points

**What it shows:**
- All major components of the system
- How data flows between components
- Where humans interact with the system
- Where testing happens

#### Diagram 1b: Data Flow Through System
Step-by-step process from user input to output:

1. **INPUT** - User sets music preferences
2. **RAG RETRIEVAL** - Load 18 songs from CSV database
3. **SCORING AGENT** - Score each song 0-7 points
4. **FILTERING AGENT** - Keep only quality songs (≥2.0)
5. **CONFIDENCE CALCULATOR** - Calculate 0-100% confidence
6. **RANKING AGENT** - Sort and select top K
7. **VALIDATION AGENT** - Check own work (bias, quality)
8. **BIAS CHECK** - Alert if >40% from one genre
9. **EXPLANATION AGENT** - Generate human-readable reasons
10. **OUTPUT** - Display recommendations & dashboard
11. **USER SEES** - Top songs with confidence & explanations
12. **USER RATES** - Rate songs 1-5 stars
13. **SYSTEM LEARNS** - Update metrics and confidence
14. **LOGGING** - Track all actions with timestamps

Also shows:
- Testing layer (11 tests verify each step)
- Guardrails (input validation, error handling)

**What it shows:**
- Complete end-to-end process
- Where each AI feature is used
- Where testing happens
- Where humans verify results
- Feedback loop for learning

#### Diagram 1c: Testing & Verification Points
Shows all verification mechanisms:

**Human Testing:**
- Run 11 automated tests
- Manual app testing
- Code review
- Bias audit

**Automated Testing:**
- 11 comprehensive tests
- Each testing different component
- All tests passing ✅

**Guardrails:**
- Input validation
- Range checking
- Error handling
- Safe defaults

**Logging:**
- Action logging
- Error logging
- Complete audit trail

**What it shows:**
- How system is tested
- Testing coverage
- Where humans verify
- Safety mechanisms

---

### 2. **System Components** (Detailed)
**File:** `diagrams/system_components.mmd`

Detailed component diagram showing:
- **8 subsystems** with color coding
- All data flows between components
- Input sources and outputs
- Where humans interact
- Where testing occurs

**Color coding:**
- 🎵 Pink: User interaction
- 🔵 Blue: Input processing
- 🟢 Green: RAG retrieval
- 🟡 Yellow: Agentic workflow
- 🔴 Red: Reliability & testing
- 🟣 Purple: Output
- 🔵 Dark blue: Data persistence
- ✅ Green: Human verification

---

### 3. **Data Flow** (Process Focused)
**File:** `diagrams/data_flow.mmd`

Linear process diagram showing:
- Each step from input to output
- Decision points (bias detection)
- Where testing validates each step
- Where guardrails protect each step

---

### 4. **Original Architecture** (Simplified)
**File:** `diagrams/architecture.mmd`

Simplified high-level architecture showing:
- Input layer
- RAG layer
- Agentic workflow
- Reliability layer
- Output layer
- Data connections

---

## How to View Diagrams

### Option 1: GitHub/GitLab
If pushed to GitHub, Mermaid diagrams render automatically in `.md` files

### Option 2: Mermaid Live Editor
Visit https://mermaid.live and paste the contents of any `.mmd` file

### Option 3: VS Code Extension
Install "Markdown Preview Mermaid Support" extension for VS Code

### Option 4: Claude/AI Tools
Paste the `.mmd` content to any AI and ask it to render as Mermaid diagram

---

## Diagram Features

### Comprehensive Coverage
✅ Shows all 3 AI features (RAG, agents, reliability)
✅ Shows all components (9+ major pieces)
✅ Shows all data flows (inputs → processing → outputs)
✅ Shows testing points (11 tests + human verification)
✅ Shows guardrails (input validation, error handling)
✅ Shows human involvement (UI, testing, verification)

### Color-Coded
✅ User interaction (pink)
✅ Data retrieval (green)
✅ Processing (yellow)
✅ Reliability (red)
✅ Output (purple)
✅ Testing (light green)

### Interactive
✅ All diagrams are Mermaid source files (editable)
✅ Can be updated and regenerated
✅ Can be embedded in documentation
✅ Can be rendered on GitHub/GitLab

---

## Understanding the System Through Diagrams

### To understand component relationships:
→ Look at **System Components diagram** (diagrams/system_components.mmd)

### To understand data flow:
→ Look at **Data Flow diagram** (diagrams/data_flow.mmd)

### To understand the complete system:
→ Read **System Overview** (diagrams/system_overview.md) - contains all 3 diagrams

### To understand how it's tested:
→ Look at **Testing & Verification diagram** in system_overview.md

### To understand high-level structure:
→ Look at **Architecture diagram** (diagrams/architecture.mmd)

---

## Files Included

```
diagrams/
├── architecture.mmd          # Simplified high-level architecture
├── system_components.mmd     # Detailed component architecture
├── data_flow.mmd            # Step-by-step process flow
└── system_overview.md       # Complete guide with 3 diagrams
```

All diagrams are in **Mermaid format** (`.mmd` or `.md` with Mermaid code blocks):
- ✅ Source-readable (not images/PNG)
- ✅ Editable (can be modified)
- ✅ Version-controllable (works with Git)
- ✅ Portable (works in any tool that supports Mermaid)

---

## Diagram Statistics

| Diagram | Type | Components | Flows | File Size |
|---------|------|-----------|-------|-----------|
| **System Overview** | Markdown | 30+ | 50+ | 14 KB |
| **System Components** | Mermaid | 25+ | 40+ | 5.2 KB |
| **Data Flow** | Mermaid | 15+ | 30+ | 4.1 KB |
| **Architecture** | Mermaid | 10+ | 15+ | 1.9 KB |
| **Total** | **4 files** | **80+** | **135+** | **25 KB** |

---

## Key Information Conveyed

### Component Architecture
✅ User interaction (Streamlit UI)
✅ Input handling (preferences)
✅ Data retrieval (RAG from CSV)
✅ Processing (5 sequential agents)
✅ Reliability (confidence, bias detection)
✅ Output (recommendations, dashboard)
✅ Persistence (user history, logging)
✅ Testing (11 tests)

### Data Flow
✅ Step 1: User input
✅ Step 2-9: Processing pipeline
✅ Step 10-14: Output and feedback
✅ Where testing validates each step
✅ Where guardrails protect each step

### Testing & Verification
✅ 11 automated tests (all passing)
✅ Manual testing points
✅ Code review
✅ Bias audit
✅ Guardrails in place
✅ Logging enabled

---

## Reading Guide

**New to the project?**
1. Start with `diagrams/system_overview.md` (Diagram 1a - Architecture)
2. Then read Diagram 1b - Data Flow
3. Finally read Diagram 1c - Testing

**Understanding a specific component?**
1. Find it in Diagram 1a (System Overview)
2. See how it connects in Diagram 1b (Data Flow)
3. See how it's tested in Diagram 1c (Testing)

**Troubleshooting an issue?**
1. Look at Data Flow diagram to understand the process
2. Check Testing & Verification diagram to see where testing validates
3. Check guardrails to see what protections exist

---

## Summary

All diagrams show:
- ✅ **Components** - All parts of the system
- ✅ **Data Flow** - How information moves through system
- ✅ **Testing** - Where humans and automated tests verify
- ✅ **Guardrails** - Error handling and validation
- ✅ **Feedback Loop** - User learning mechanism
- ✅ **AI Features** - RAG, agents, reliability all visible

**The diagrams are comprehensive, clear, and show how the entire AI system works together.**

---

For more information, see:
- [README.md](../README.md) - Feature documentation
- [ARCHITECTURE.md](../ARCHITECTURE.md) - Detailed system design
- [REQUIREMENTS_CHECKLIST.md](../REQUIREMENTS_CHECKLIST.md) - Requirements verification
