document.addEventListener('DOMContentLoaded', () => {
  const avatar = new ReactiveAvatar('avatarCanvas');
  const audio = new AudioController();
  
  let currentSessionId = null;
  let currentRound = 0;
  let totalRounds = 3;
  let preConfidence = 3;
  let postConfidence = 5;
  let currentPersona = 'alex_tech';

  function showView(viewId) {
    document.querySelectorAll('.view-section').forEach(el => el.classList.remove('active'));
    document.getElementById(viewId).classList.add('active');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  document.querySelectorAll('.persona-option').forEach(el => {
    el.addEventListener('click', () => {
      document.querySelectorAll('.persona-option').forEach(p => p.classList.remove('selected'));
      el.classList.add('selected');
      currentPersona = el.dataset.persona;
    });
  });

  document.querySelectorAll('#preConfidenceStars .star').forEach(star => {
    star.addEventListener('click', () => {
      preConfidence = parseInt(star.dataset.val);
      document.querySelectorAll('#preConfidenceStars .star').forEach(s => {
        s.classList.toggle('selected', parseInt(s.dataset.val) <= preConfidence);
      });
    });
  });

  document.querySelectorAll('#postConfidenceStars .star').forEach(star => {
    star.addEventListener('click', () => {
      postConfidence = parseInt(star.dataset.val);
      document.querySelectorAll('#postConfidenceStars .star').forEach(s => {
        s.classList.toggle('selected', parseInt(s.dataset.val) <= postConfidence);
      });
    });
  });

  const rngNps = document.getElementById('rngNps');
  if (rngNps) {
    rngNps.addEventListener('input', (e) => {
      document.getElementById('lblNpsValue').textContent = `${e.target.value} / 10`;
    });
  }

  document.getElementById('btnStartInterview').addEventListener('click', async () => {
    const track = document.getElementById('selectTrack').value;
    try {
      const data = await ApiClient.startSession(currentPersona, track, "Early Career", preConfidence);
      currentSessionId = data.session_id;
      currentRound = 0;
      totalRounds = data.total_questions;

      document.getElementById('badgeInterviewerName').textContent = data.persona_name;
      document.getElementById('lblCurrentRound').textContent = "1";
      document.getElementById('lblTotalRounds').textContent = totalRounds;
      document.getElementById('lblQuestionText').textContent = data.first_question;
      document.getElementById('txtCandidateAnswer').value = '';

      showView('viewInterview');
      AnalyticsTracker.startSessionTimer();

      avatar.setState('speaking');
      document.getElementById('avatarStatusText').textContent = "Interviewer speaking...";
      audio.speak(`${data.persona_greeting} Let's begin. ${data.first_question}`, 
        () => avatar.setState('speaking'),
        () => {
          avatar.setState('listening');
          document.getElementById('avatarStatusText').textContent = "Listening to you...";
        }
      );
    } catch (e) {
      alert("Error starting interview session: " + e.message);
    }
  });

  const btnMic = document.getElementById('btnToggleMic');
  const speechWave = document.getElementById('speechWave');
  
  btnMic.addEventListener('click', () => {
    if (!audio.isRecording) {
      const success = audio.startListening((transcript) => {
        document.getElementById('txtCandidateAnswer').value = transcript;
      });
      if (success) {
        btnMic.classList.add('recording');
        document.getElementById('lblMicStatus').textContent = "Recording...";
        speechWave.classList.add('active');
        avatar.setState('listening');
      }
    } else {
      audio.stopListening();
      btnMic.classList.remove('recording');
      document.getElementById('lblMicStatus').textContent = "Start Speaking";
      speechWave.classList.remove('active');
      avatar.setState('idle');
    }
  });

  document.getElementById('btnSubmitAnswer').addEventListener('click', async () => {
    const answer = document.getElementById('txtCandidateAnswer').value.trim();
    if (!answer) {
      alert("Please provide an answer before submitting.");
      return;
    }

    audio.stopListening();
    btnMic.classList.remove('recording');
    document.getElementById('lblMicStatus').textContent = "Start Speaking";
    speechWave.classList.remove('active');

    avatar.setState('thinking');
    document.getElementById('avatarStatusText').textContent = "Analyzing answer...";

    try {
      const resp = await ApiClient.submitTurn(currentSessionId, currentRound, answer, 1.2);
      document.getElementById('lblInterimFeedback').textContent = resp.interviewer_feedback;
      document.getElementById('progressBarFill').style.width = `${resp.progress_percentage}%`;

      if (resp.is_completed) {
        avatar.setState('speaking');
        audio.speak("Thank you. That concludes our mock interview. Generating your diagnostic scorecard now.", null, async () => {
          loadScorecard();
        });
      } else {
        currentRound++;
        document.getElementById('lblCurrentRound').textContent = currentRound + 1;
        document.getElementById('lblQuestionText').textContent = resp.next_question;
        document.getElementById('txtCandidateAnswer').value = '';

        avatar.setState('speaking');
        document.getElementById('avatarStatusText').textContent = "Asking follow-up...";
        audio.speak(`${resp.interviewer_feedback} Next question: ${resp.next_question}`, 
          () => avatar.setState('speaking'),
          () => {
            avatar.setState('listening');
            document.getElementById('avatarStatusText').textContent = "Listening...";
          }
        );
      }
    } catch (e) {
      alert("Error submitting answer: " + e.message);
    }
  });

  async function loadScorecard() {
    showView('viewScorecard');
    try {
      const evalData = await ApiClient.getEvaluation(currentSessionId);
      document.getElementById('lblOverallScore').textContent = evalData.overall_score;
      document.getElementById('lblHiringBadge').textContent = evalData.hiring_recommendation.toUpperCase();
      document.getElementById('lblActionableTakeaway').textContent = evalData.actionable_takeaway;

      document.getElementById('valStarScore').textContent = `${evalData.star_method_score}%`;
      document.getElementById('barStar').style.width = `${evalData.star_method_score}%`;

      document.getElementById('valTechScore').textContent = `${evalData.technical_depth_score}%`;
      document.getElementById('barTech').style.width = `${evalData.technical_depth_score}%`;

      document.getElementById('valClarityScore').textContent = `${evalData.verbal_clarity_score}%`;
      document.getElementById('barClarity').style.width = `${evalData.verbal_clarity_score}%`;

      document.getElementById('valOwnershipScore').textContent = `${evalData.ownership_score}%`;
      document.getElementById('barOwnership').style.width = `${evalData.ownership_score}%`;

      document.getElementById('valConfidenceScore').textContent = `${evalData.confidence_score}%`;
      document.getElementById('barConfidence').style.width = `${evalData.confidence_score}%`;

      const container = document.getElementById('turnEvaluationsContainer');
      container.innerHTML = evalData.turn_evaluations.map((t, idx) => `
        <div class="turn-card">
          <div class="turn-q">Q${idx+1}: ${t.question}</div>
          <div class="turn-critique"><strong>Critique:</strong> ${t.critique}</div>
          <div class="turn-exemplar"><strong>AI Gold Standard Rewrite:</strong> ${t.exemplar_rewrite}</div>
        </div>
      `).join('');
    } catch (e) {
      console.error(e);
    }
  }

  document.getElementById('btnSubmitFeedback').addEventListener('click', async () => {
    const nps = parseInt(document.getElementById('rngNps').value);
    const feedback = document.getElementById('txtQualitativeFeedback').value.trim();
    await ApiClient.submitFeedback(currentSessionId, postConfidence, nps, feedback);
    alert("Thank you! Your validation feedback and confidence jump have been logged.");
  });

  document.getElementById('btnRestart').addEventListener('click', () => {
    showView('viewSetup');
  });

  document.getElementById('btnNavAnalytics').addEventListener('click', async () => {
    const stats = await ApiClient.getAnalytics();
    document.getElementById('statStarted').textContent = stats.total_sessions_started;
    document.getElementById('statCompleted').textContent = stats.total_sessions_completed;
    document.getElementById('statCompRate').textContent = `${stats.completion_rate_percent}%`;
    document.getElementById('statAvgNps').textContent = `${stats.average_nps}/10`;

    const container = document.getElementById('testimonialsContainer');
    container.innerHTML = stats.recent_testimonials.map(t => `
      <div class="testimonial-item">
        "${t.quote}" — <strong>NPS: ${t.nps}/10</strong> (Confidence post-mock: ${t.confidence_after}/5)
      </div>
    `).join('') || '<p style="font-size:0.8rem; color:#64748b;">No text testimonials yet.</p>';

    document.getElementById('modalAnalytics').classList.add('active');
  });

  document.getElementById('btnCloseModal').addEventListener('click', () => {
    document.getElementById('modalAnalytics').classList.remove('active');
  });
});
