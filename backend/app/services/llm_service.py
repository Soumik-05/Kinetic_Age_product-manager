from typing import Dict, Any, List

class LLMService:
    @classmethod
    def generate_interview_response(cls, persona: Dict[str, Any], question: str, user_answer: str, turn_index: int) -> Dict[str, Any]:
        word_count = len(user_answer.strip().split())
        if word_count < 15:
            reaction = "skeptical"
            feedback = f"That was quite brief. In a real interview with {persona['name']}, brevity without specific metrics hurts your credibility."
        elif word_count > 120:
            reaction = "nodding"
            feedback = "Detailed breakdown. Make sure to keep your final punchline tightly tied to the measurable outcome."
        else:
            reaction = "speaking"
            feedback = "Solid structure. You addressed the core scenario directly."
        return {"reaction": reaction, "feedback": feedback}

    @classmethod
    def evaluate_full_interview(cls, persona: Dict[str, Any], turns: List[Dict[str, Any]]) -> Dict[str, Any]:
        turn_evaluations = []
        for idx, t in enumerate(turns):
            ans = t.get("user_answer", "")
            words = len(ans.split())
            star_score = min(9, max(5, 6 + (1 if "result" in ans.lower() or "improved" in ans.lower() or "%" in ans else 0) + (1 if words > 40 else -1)))
            tech_score = min(10, max(5, 7 + (1 if any(w in ans.lower() for w in ["database", "latency", "system", "architecture", "api", "framework", "user"]) else 0)))
            clarity_score = min(9, max(6, 8 if 30 <= words <= 100 else 6))
            critique = "Strong initiative highlighted. To level this up to top-tier caliber, explicitly quantify the business impact (e.g. '% decrease in latency' or 'X hours saved')."
            exemplar = "Situation: In our system, we faced high latency spikes under load. Task: I was responsible for diagnosing the bottleneck. Action: I profiled the slow queries, added Redis caching, and indexed key tables. Result: Latency dropped from 850ms to 42ms with 99.9% uptime."
            turn_evaluations.append({
                "question": t.get("question", f"Question {idx+1}"),
                "user_answer": ans,
                "star_score": star_score,
                "technical_score": tech_score,
                "clarity_score": clarity_score,
                "critique": critique,
                "exemplar_rewrite": exemplar
            })
        avg_star = int(sum(te["star_score"] for te in turn_evaluations) / max(1, len(turn_evaluations)) * 10)
        avg_tech = int(sum(te["technical_score"] for te in turn_evaluations) / max(1, len(turn_evaluations)) * 10)
        avg_clarity = int(sum(te["clarity_score"] for te in turn_evaluations) / max(1, len(turn_evaluations)) * 10)
        avg_ownership = 82
        avg_confidence = 78
        overall = int((avg_star * 0.25) + (avg_tech * 0.25) + (avg_clarity * 0.20) + (avg_ownership * 0.15) + (avg_confidence * 0.15))
        recommendation = "Strong Hire" if overall >= 85 else ("Hire" if overall >= 72 else ("Lean Hire" if overall >= 60 else "No Hire"))
        return {
            "overall_score": overall,
            "hiring_recommendation": recommendation,
            "star_method_score": avg_star,
            "technical_depth_score": avg_tech,
            "verbal_clarity_score": avg_clarity,
            "ownership_score": avg_ownership,
            "confidence_score": avg_confidence,
            "strengths": ["Directness in addressing the interviewer's main scenario.", "Demonstrated good composure and structured progression.", "Avoided excessive filler phrases and maintained solid technical grounding."],
            "critical_blind_spots": ["Needs sharper emphasis on the 'Result' metric in STAR answers.", "Tendency to describe what the team did rather than highlighting individual technical ownership ('I' vs 'We')."],
            "turn_evaluations": turn_evaluations,
            "actionable_takeaway": "Frame your answers using the 10-30-60 rule: 10% Situation, 30% Task & Approach, 60% Your Direct Action & Measurable Impact."
        }
