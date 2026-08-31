import json
from backend.app.agents.persona_manager import PersonaManager
from backend.app.services.llm_service import LLMService
from backend.app.models.database import get_db

class EvaluatorAgent:
    @staticmethod
    def evaluate_session(session_id: str):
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
        evaluation = LLMService.evaluate_full_interview(persona, turns)
        evaluation["session_id"] = session_id
        cursor.execute(
            'UPDATE sessions SET evaluation_json = ? WHERE session_id = ?',
            (json.dumps(evaluation), session_id)
        )
        conn.commit()
        conn.close()
        return evaluation
