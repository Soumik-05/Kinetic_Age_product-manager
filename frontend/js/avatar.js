class ReactiveAvatar {
  constructor(canvasId) {
    this.canvas = document.getElementById(canvasId);
    this.ctx = this.canvas.getContext('2d');
    this.state = 'idle';
    this.mouthOpenness = 0;
    this.eyeBlink = 0;
    this.blinkTimer = 0;
    this.breathCycle = 0;
    this.themeColor = '#38bdf8';
    this.init();
  }

  init() {
    this.animate = this.animate.bind(this);
    requestAnimationFrame(this.animate);
  }

  setState(newState, themeColor = null) {
    this.state = newState;
    if (themeColor) this.themeColor = themeColor;
  }

  animate(timestamp) {
    this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);
    this.breathCycle += 0.03;
    const breathY = Math.sin(this.breathCycle) * 3;
    
    this.blinkTimer++;
    if (this.blinkTimer > 180) {
      this.eyeBlink = Math.sin((this.blinkTimer - 180) * 0.3);
      if (this.blinkTimer > 190) { this.blinkTimer = 0; this.eyeBlink = 0; }
    }

    if (this.state === 'speaking') {
      this.mouthOpenness = 0.2 + Math.abs(Math.sin(timestamp * 0.015)) * 0.6;
    } else if (this.state === 'idle' || this.state === 'listening') {
      this.mouthOpenness = 0;
    }

    const cx = this.canvas.width / 2;
    const cy = (this.canvas.height / 2) + breathY;

    const gradient = this.ctx.createRadialGradient(cx, cy, 50, cx, cy, 180);
    gradient.addColorStop(0, this.state === 'listening' ? 'rgba(244,63,94,0.15)' : 'rgba(56,189,248,0.12)');
    gradient.addColorStop(1, 'transparent');
    this.ctx.fillStyle = gradient;
    this.ctx.beginPath();
    this.ctx.arc(cx, cy, 180, 0, Math.PI * 2);
    this.ctx.fill();

    this.ctx.fillStyle = '#1e293b';
    this.ctx.beginPath();
    this.ctx.ellipse(cx, cy + 160, 110, 60, 0, 0, Math.PI * 2);
    this.ctx.fill();

    this.ctx.fillStyle = '#334155';
    this.ctx.beginPath();
    this.ctx.ellipse(cx, cy, 75, 95, 0, 0, Math.PI * 2);
    this.ctx.fill();

    const faceGrad = this.ctx.createLinearGradient(cx - 70, cy - 90, cx + 70, cy + 90);
    faceGrad.addColorStop(0, '#1e293b');
    faceGrad.addColorStop(1, '#0f172a');
    this.ctx.fillStyle = faceGrad;
    this.ctx.beginPath();
    this.ctx.ellipse(cx, cy, 70, 90, 0, 0, Math.PI * 2);
    this.ctx.fill();

    const eyeOffsetX = 26;
    const eyeOffsetY = -12;
    const eyeHeight = Math.max(2, 9 * (1 - this.eyeBlink));
    
    this.ctx.fillStyle = this.themeColor;
    this.ctx.beginPath();
    this.ctx.ellipse(cx - eyeOffsetX, cy + eyeOffsetY, 6, eyeHeight, 0, 0, Math.PI * 2);
    this.ctx.fill();

    this.ctx.beginPath();
    this.ctx.ellipse(cx + eyeOffsetX, cy + eyeOffsetY, 6, eyeHeight, 0, 0, Math.PI * 2);
    this.ctx.fill();

    this.ctx.strokeStyle = this.themeColor;
    this.ctx.lineWidth = 3;
    this.ctx.beginPath();
    if (this.state === 'skeptical') {
      this.ctx.moveTo(cx - 36, cy - 28); this.ctx.lineTo(cx - 16, cy - 24);
      this.ctx.moveTo(cx + 16, cy - 32); this.ctx.lineTo(cx + 36, cy - 20);
    } else {
      this.ctx.moveTo(cx - 36, cy - 26); this.ctx.lineTo(cx - 16, cy - 26);
      this.ctx.moveTo(cx + 16, cy - 26); this.ctx.lineTo(cx + 36, cy - 26);
    }
    this.ctx.stroke();

    const mouthY = cy + 40;
    const mouthWidth = 24;
    const currentMouthHeight = Math.max(3, 20 * this.mouthOpenness);

    this.ctx.fillStyle = '#090d16';
    this.ctx.strokeStyle = this.themeColor;
    this.ctx.lineWidth = 2;
    this.ctx.beginPath();
    this.ctx.ellipse(cx, mouthY, mouthWidth, currentMouthHeight, 0, 0, Math.PI * 2);
    this.ctx.fill();
    this.ctx.stroke();

    requestAnimationFrame(this.animate);
  }
}
