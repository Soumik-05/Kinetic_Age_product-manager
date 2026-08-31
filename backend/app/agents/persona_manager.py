from typing import Dict, Any

class PersonaManager:
    PERSONAS: Dict[str, Dict[str, Any]] = {
        "alex_tech": {
            "id": "alex_tech",
            "name": "Alex Vance",
            "role": "Bar Raiser & Staff Infrastructure Engineer (FAANG)",
            "avatar_style": "sharp_analytical",
            "greeting": "Hi, I'm Alex. We're looking for high technical rigor, clear architectural thinking, and zero buzzwords. Let's get right into it.",
            "tone": "Direct, challenging, cuts through superficial answers, pushes for technical depth and trade-offs.",
            "avatar_color": "#38bdf8",
            "starter_questions": [
                "Tell me about a complex project you built from scratch. Specifically, what was the most difficult architectural bottleneck you encountered, and how did you resolve it?",
                "Suppose your backend microservice experiences an abrupt 10x traffic spike and database latency quadruples. Walk me through your step-by-step diagnostic and mitigation strategy.",
                "Describe a situation where you had a major technical disagreement with a teammate or lead regarding architecture. How did you resolve it with data?"
            ]
        },
        "maya_pm": {
            "id": "maya_pm",
            "name": "Maya Lin",
            "role": "Group Product Manager (High-Growth AI Startup)",
            "avatar_style": "strategic_empathetic",
            "greeting": "Welcome! I'm Maya. Today we'll explore your problem-solving process, how you handle ambiguity, and your communication style.",
            "tone": "Supportive yet rigorous on user empathy, business metrics, and structured STAR frameworks.",
            "avatar_color": "#a855f7",
            "starter_questions": [
                "Walk me through a time when you had to make a high-stakes product decision with ambiguous or incomplete data. What framework did you use?",
                "Tell me about a project that failed or missed its initial target. What went wrong, what was your role, and what specific change did you implement afterward?",
                "How do you prioritize competing requests from aggressive sales stakeholders versus an overburdened engineering team?"
            ]
        },
        "vikram_startup": {
            "id": "vikram_startup",
            "name": "Vikram Rao",
            "role": "CTO & Co-Founder (Fintech Scaler)",
            "avatar_style": "fast_paced_pragmatic",
            "greeting": "Hey! I'm Vikram. We value speed of execution, ownership, and practical trade-offs. Let's see how you think on your feet.",
            "tone": "Energetic, fast-paced, focuses on MVP pragmatism, delivery speed, and business impact.",
            "avatar_color": "#10b981",
            "starter_questions": [
                "You have 48 hours to launch an MVP for an unproven AI feature. What do you build, what do you intentionally cut, and how do you measure Day 1 traction?",
                "Tell me about a time you took extreme ownership over an issue that wasn't technically your responsibility. What happened?",
                "If you had to choose between shipping a 95% reliable feature today vs a 99.9% reliable feature in 3 weeks, what metrics decide your choice?"
            ]
        }
    }

    @classmethod
    def get_persona(cls, persona_id: str) -> Dict[str, Any]:
        return cls.PERSONAS.get(persona_id, cls.PERSONAS["alex_tech"])

    @classmethod
    def get_all_personas(cls):
        return list(cls.PERSONAS.values())
