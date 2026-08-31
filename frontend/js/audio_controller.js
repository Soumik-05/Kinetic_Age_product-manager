class AudioController {
  constructor() {
    this.synth = window.speechSynthesis;
    this.recognition = null;
    this.isRecording = false;
    this.onTranscriptUpdate = null;
    this.initSTT();
  }

  initSTT() {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (SpeechRecognition) {
      this.recognition = new SpeechRecognition();
      this.recognition.continuous = true;
      this.recognition.interimResults = true;
      this.recognition.lang = 'en-US';
      this.recognition.onresult = (event) => {
        let fullTranscript = '';
        for (let i = 0; i < event.results.length; i++) {
          fullTranscript += event.results[i][0].transcript + ' ';
        }
        if (this.onTranscriptUpdate) {
          this.onTranscriptUpdate(fullTranscript.trim());
        }
      };
    }
  }

  startListening(callback) {
    if (!this.recognition) return false;
    this.onTranscriptUpdate = callback;
    try {
      this.recognition.start();
      this.isRecording = true;
      return true;
    } catch (e) {
      return true;
    }
  }

  stopListening() {
    if (this.recognition && this.isRecording) {
      this.recognition.stop();
      this.isRecording = false;
    }
  }

  speak(text, onStart = null, onEnd = null) {
    if (!this.synth) { if (onEnd) onEnd(); return; }
    this.synth.cancel();
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.rate = 1.0;
    utterance.pitch = 1.0;
    utterance.onstart = () => { if (onStart) onStart(); };
    utterance.onend = () => { if (onEnd) onEnd(); };
    utterance.onerror = () => { if (onEnd) onEnd(); };
    this.synth.speak(utterance);
  }
}
