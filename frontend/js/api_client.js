const API_BASE = '/api';

const ApiClient = {
  async startSession(personaId, track, candidateExperience, preConfidenceScore) {
    const res = await fetch(`${API_BASE}/interview/session/start`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        persona_id: personaId,
        track,
        candidate_experience: candidateExperience,
        pre_confidence_score: preConfidenceScore
      })
    });
    return await res.json();
  },

  async submitTurn(sessionId, questionIndex, userTranscript, latencySec) {
    const res = await fetch(`${API_BASE}/interview/session/turn`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        session_id: sessionId,
        question_index: questionIndex,
        user_transcript: userTranscript,
        response_latency_sec: latencySec
      })
    });
    return await res.json();
  },

  async getEvaluation(sessionId) {
    const res = await fetch(`${API_BASE}/eval/session/${sessionId}/evaluate`);
    return await res.json();
  },

  async submitFeedback(sessionId, postConfidence, nps, feedback) {
    const res = await fetch(`${API_BASE}/analytics/feedback`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        session_id: sessionId,
        post_confidence_score: postConfidence,
        nps_rating: nps,
        qualitative_feedback: feedback,
        would_recommend: true
      })
    });
    return await res.json();
  },

  async getAnalytics() {
    const res = await fetch(`${API_BASE}/analytics/metrics`);
    return await res.json();
  }
};
