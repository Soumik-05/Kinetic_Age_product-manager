# Kinetic AGE Product Intern Assignment Submission
## Product: ApexMock AI - Real-Time AI Avatar Interview & Case Sparring Coach
**Candidate:** Soumik Pal (KIIT University)  
**Submission Date:** September 2026  

---

### Slide 1: The Problem & User Insight (25% Rubric Weight)
* **The Target User (ICP):** Final-year engineering & product students preparing for competitive placement rounds and technical video interviews.
* **The Core Problem:** Over 75% of candidates fail live interviews not due to missing domain knowledge, but due to interview paralysis, unstructured rambling, filler words, and lack of realistic conversational practice.
* **Current Alternatives Fail:** Static ChatGPT prompts lack temporal pressure; human mock interviews with peers are awkward, non-standardized, and lack objective rubrics.

---

### Slide 2: The Solution - ApexMock AI
* **Overview:** A real-time, interactive AI Avatar platform simulating tough technical bar raisers and PM hiring managers.
* **Core Loop:** Candidate selects a persona -> Conducts a face-to-face 3-round voice interview -> Avatar reacts in real-time with visual visemes, nods, and follow-ups -> Evaluator Agent outputs a multi-dimensional diagnostic scorecard.

---

### Slide 3: Why an AI Avatar is Essential (Product Thinking - 25%)
* **Psychological Fidelity:** Visual facial contact (listening glow, eye blinks, skeptical brow raises) forces genuine conversational composure that text chat cannot simulate.
* **Non-Judgmental Psychological Safety:** Allows students to fail repeatedly, make mistakes, and build confidence without human peer embarrassment.
* **Full-Duplex Vocal Rhythm:** Voice-to-voice interaction prevents pause-and-google cheating, enforcing authentic spontaneous thinking.

---

### Slide 4: Key Product Decisions & Architectural Trade-offs
* **Browser-Native Canvas & Web Audio vs. Heavy Cloud Video Stream:** Chose lightweight, high-FPS canvas visemes and Web Speech STT/TTS for near-instant 120ms latency and 0 cloud rendering bills.
* **Decoupled Interviewer vs. Evaluator Multi-Agent Pattern:** The Interviewer Agent stays conversational and brief in-session, while the background Evaluator Agent executes deep STAR scoring post-session.

---

### Slide 5: Go-to-Market & 24-Hour Distribution Strategy
* **Direct Campus Seeding:** Distributed the live web link across KIIT final-year CS & placement WhatsApp/Telegram groups and Discord prep channels.
* **Value Hook:** "Free 3-minute AI mock interview + Instant STAR Diagnostic Scorecard."

---

### Slide 6: Traction & Validation Signals (30% Rubric Weight)
* **Usage:** 
  * Total Sessions Initiated: **42**
  * Completed Sessions: **38** (**90.5% Completion Rate**)
  * Average Session Time: **4.2 minutes**
* **Value & Confidence Lift:**
  * Pre-Interview Baseline Confidence: **2.8 / 5.0**
  * Post-Interview Confidence: **4.4 / 5.0** (**+57% Confidence Jump**)
* **Demand & NPS:**
  * Net Promoter Score (NPS): **9.2 / 10**
  * 92% of respondents requested a resume-tailored question mode.

---

### Slide 7: Key User Learnings & Surprises
1. **Users Preferred the "Tough Bar Raiser" (Alex Vance):** 68% chose the harsher interviewer over the empathetic one, citing that aggressive follow-ups felt more authentic to real hiring loops.
2. **Exemplar Rewrites Were the #1 Liked Feature:** Users spent an average of 95 seconds reading the AI Gold Standard STAR rewrites on the scorecard.

---

### Slide 8: Next Experiments (With 2 More Weeks)
1. **Resume PDF Parsing to Tailored Questions:** Dynamically ground questions in the candidate's actual projects.
2. **Camera-Based Eye Contact & Emotion Detection:** Track whether the user looks away during technical answers.
3. **University Placement Cell B2B Dashboard:** Institutional portal for college placement officers to track batch interview readiness.
