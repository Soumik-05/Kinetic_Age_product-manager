const AnalyticsTracker = {
  sessionStartTime: null,
  startSessionTimer() { this.sessionStartTime = Date.now(); },
  getSessionDurationSec() {
    if (!this.sessionStartTime) return 0;
    return Math.round((Date.now() - this.sessionStartTime) / 1000);
  }
};
