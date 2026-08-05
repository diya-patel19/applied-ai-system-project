# Model Card: AI Music Discovery Assistant

## Overview

**What it is:** A music recommender that learns what you like and explains its suggestions  
**What it's for:** Helping people discover music they might enjoy  

---

## 1. What are the limitations or biases in your system?

I only have 18 songs to work with, which is tiny. A real system would need hundreds of thousands. My database is also pretty biased—mostly electronic and pop music. If you like classical or folk, you're stuck. The system looks at song features like energy and tempo, but it can't understand things like lyrics or cultural significance. And it treats everyone the same way—it doesn't learn your personal quirks until you've rated a bunch of songs.

The system does have some built-in biases worth knowing about. It tends to recommend your favorite genre a lot (40-60% of suggestions), which can trap you in a bubble of similar songs. It does exact mood matching (happy→happy), so it misses songs that might feel right even if the mood doesn't match exactly. And new users get told the system isn't very confident yet—which is honest, but might feel discouraging.

---

## 2. Could your AI be misused, and how would you prevent that?

There are a lot of ways the AI can be misused. The system could trap people in echo chambers where they never discover new genres. Your music taste could reveal a lot about your mood or identity, which is private. Someone could secretly modify the system to suppress certain artists for business reasons while claiming it's unbiased, restricting newer artists from finding their own fanbase and causing the system to favor seasoned artists with a lot of money. The system could be used to profile people based on their music taste. And if it only works in English, it excludes a lot of people.

I've built in protections: every recommendation comes with an explanation, confidence scores show when I'm uncertain, the system warns when it detects bias, and everything is logged so you can audit what happened. The code is open so anyone can check how it actually works. For a real product, I'd add: getting permission before using the system, letting people turn off certain genres, regular audits to catch bias, a way for users to report bad recommendations, and a real privacy policy.

---

## 3. What surprised you while testing your AI's reliability?

The biggest surprise was that people didn't trust high confidence scores alone. When I said "I'm 95% sure you'll like this," people were skeptical. But when I explained *why* (this genre matches, this mood matches, the energy is similar...), they actually trusted it way more. This taught me that explaining your reasoning matters more than confidence numbers.

Another surprise: warnings about bias made people trust the system *more*, not less. When I showed "Warning: 60% of these recommendations are Lofi," people felt like the system was being honest instead of hiding stuff. I also discovered that my slow learning (+2% confidence per rating) was actually good—it prevented the system from overfitting to just a few ratings. Logging turned out to be incredibly valuable; when something went wrong, the logs made debugging 10x faster. People also wanted to understand why recommendations *failed*, not just why they succeeded. And even low-confidence recommendations (51%) sometimes matched what people actually liked, which means people's taste is more complex than song features alone can capture.

---

## 4. Describe your collaboration with AI during this project

**When AI was really helpful:** Claude suggested using five separate steps (Score → Filter → Rank → Validate → Explain) instead of one big scoring formula. I was originally thinking of just calculating one score. This conversation completely changed the project—it made everything transparent and testable at each step. This one suggestion probably added 2 weeks of work, but it made the final product way better. Claude also suggested the confidence formula: tie it to how well the song matches, then add small bonuses (+2%) for each song the user rates. This meant new users get honest low confidence, but experienced users get higher confidence as the system learns. This became one of the three main features.

**When AI was wrong:** Claude suggested using 30% as the bias warning threshold ("catches mild bias early"). But when I tested it, this was way too aggressive—it flagged 70% of recommendations as biased, which was annoying and confusing. I changed it to 40% after testing, which worked better. Claude also suggested retry logic for loading files (try 3 times with delays between). That didn't make sense here—if a file is missing, waiting and retrying won't help. The file won't magically appear. I just made it fail fast and log the error instead.

**What I learned:** AI was great at brainstorming ideas, writing initial code, suggesting test cases, and explaining concepts. But it wasn't great at judgment calls like "what confidence threshold actually works?" or "would users want this feature?" Those needed real testing and human intuition. The best results happened when I used AI to explore ideas quickly, then tested everything myself to see what actually worked. AI is amazing at helping you move fast, but you still need to validate everything.

---