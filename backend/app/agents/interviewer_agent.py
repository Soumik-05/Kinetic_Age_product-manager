import uuid
import json
from datetime import datetime
from backend.app.agents.persona_manager import PersonaManager
from backend.app.services.llm_service import LLMService
from backend.app.models.database import get_db
from backend.app.config import settings

class InterviewerAgent:
    @staticmethod
    def start_session(persona_id: str, track: str, candidate_experience: str, pre_confidence_score: int):
        session_id = str(uuid.uuid4())[:8]
        persona = PersonaManager.get_persona(persona_id)
        first_question = persona["starter_questions"][0]
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            '''
            INSERT INTO sessions (session_id, persona_id, track, candidate_experience, pre_confidence_score, current_question_index, turns_json)
            VALUES (?, ?, ?, ?, ?, 0, ?)
            ''',
            (session_id, persona_id, track, candidate_experience, pre_confidence_score, json.dumps([]))
        )
        conn.commit()
        conn.close()
        return {
            "session_id": session_id,
            "persona_name": persona["name"],
            "persona_role": persona["role"],
            "persona_greeting": persona["greeting"],
            "first_question": first_question,
            "total_questions": settings.MAX_QUESTIONS_PER_SESSION
        }

    @staticmethod
    def process_turn(session_id: str, question_index: int, user_transcript: str, response_latency_sec: float = 0.0):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM sessions WHERE session_id = ?', (session_id,))
        row = cursor.fetchone()
        if not row:
            conn.close()
            raise ValueError("Session not found")
        persona_id = row["persona_id"]
        persona = PersonaManager.get_persona(persona_id)
        turns = json.loads(row["turns_json"])
        current_question = persona["starter_questions"][question_index] if question_index < len(persona["starter_questions"]) else "Final Thoughts"
        turn_data = {
            "question_index": question_index,
            "question": current_question,
            "user_answer": user_transcript,
            "latency_sec": response_latency_sec,
            "timestamp": datetime.utcnow().isoformat()
        }
        turns.append(turn_data)
        llm_response = LLMService.generate_interview_response(persona, current_question, user_transcript, question_index)
        next_index = question_index + 1
        is_completed = next_index >= settings.MAX_QUESTIONS_PER_SESSION
        next_question = persona["starter_questions"][next_index] if not is_completed else None
        status = "completed" if is_completed else "in_progress"
        completed_at = datetime.utcnow().isoformat() if is_completed else None
        cursor.execute(
            '''
            UPDATE sessions 
            SET current_question_index = ?, turns_json = ?, status = ?, completed_at = ?
            WHERE session_id = ?
            ''',
            (next_index, json.dumps(turns), status, completed_at, session_id)
        )
        conn.commit()
        conn.close()
        progress = int((next_index / settings.MAX_QUESTIONS_PER_SESSION) * 100)
        return {
            "avatar_reaction": llm_response["reaction"],
            "interviewer_feedback": llm_response["feedback"],
            "next_question": next_question,
            "is_completed": is_completed,
            "progress_percentage": min(100, progress)
        }
