/**
 * Universo de fantasía: nebulosas suaves, constelaciones tenues,
 * polvo estelar flotante, estrellas fugaces y fuegos artificiales dorados.
 */
export function createBackgroundEffects(canvas) {
  const ctx = canvas.getContext("2d");
  let width = 0;
  let height = 0;
  let stars = [];
  let dust = [];
  let shootingStars = [];
  const fireworks = [];

  function resize() {
    width = canvas.width = window.innerWidth;
    height = canvas.height = window.innerHeight;

    const starCount = Math.min(165, Math.floor((width * height) / 6800));
    const starPalette = [
      "255,248,225",
      "245,225,181",
      "200,220,255",
      "232,195,255",
    ];

    stars = Array.from({ length: starCount }, () => ({
      x: Math.random() * width,
      y: Math.random() * height,
      radius: Math.random() * 1.9 + 0.35,
      speed: Math.random() * 0.018 + 0.004,
      phase: Math.random() * Math.PI * 2,
      color: starPalette[Math.floor(Math.random() * starPalette.length)],
      isBright: Math.random() > 0.88,
    }));

    const dustCount = Math.min(45, Math.floor(width / 28));
    dust = Array.from({ length: dustCount }, () => ({
      x: Math.random() * width,
      y: Math.random() * height,
      r: Math.random() * 2.2 + 0.8,
      vx: (Math.random() - 0.5) * 0.16,
      vy: -0.08 - Math.random() * 0.22,
      alpha: Math.random() * 0.45 + 0.15,
      phase: Math.random() * Math.PI * 2,
    }));
  }

  function spawnShootingStar() {
    shootingStars.push({
      x: Math.random() * width * 0.85,
      y: Math.random() * height * 0.35,
      vx: 6 + Math.random() * 4.5,
      vy: 2.2 + Math.random() * 2.4,
      len: 70 + Math.random() * 65,
      alpha: 0.95,
    });
  }

  function launchFirework(x = null, y = null) {
    const ox = x ?? width * (0.2 + Math.random() * 0.6);
    const oy = y ?? height * (0.15 + Math.random() * 0.45);
    const palette = ["#FFF5D6", "#F5E1B5", "#D4AF37", "#E8A4B8", "#C8DCFF"];
    for (let i = 0; i < 55; i++) {
      const a = (Math.PI * 2 * i) / 55 + (Math.random() - 0.5) * 0.2;
      const s = 1.2 + Math.random() * 4.0;
      fireworks.push({
        x: ox,
        y: oy,
        vx: Math.cos(a) * s,
        vy: Math.sin(a) * s,
        alpha: 1,
        decay: 0.013 + Math.random() * 0.006,
        size: 1.4 + Math.random() * 1.4,
        color: palette[i % palette.length],
      });
    }
  }

  function triggerCelebrationBurst() {
    launchFirework(width * 0.5, height * 0.3);
    setTimeout(() => launchFirework(width * 0.22, height * 0.38), 240);
    setTimeout(() => launchFirework(width * 0.78, height * 0.35), 420);
  }

  function drawConstellations() {
    ctx.lineWidth = 0.6;
    for (let i = 0; i < stars.length; i++) {
      const a = stars[i];
      if (!a.isBright) continue;
      for (let j = i + 1; j < stars.length; j++) {
        const b = stars[j];
        if (!b.isBright) continue;
        const dx = a.x - b.x;
        const dy = a.y - b.y;
        const dist = Math.hypot(dx, dy);
        if (dist < 145) {
          ctx.strokeStyle = `rgba(245, 225, 181, ${(1 - dist / 145) * 0.14})`;
          ctx.beginPath();
          ctx.moveTo(a.x, a.y);
          ctx.lineTo(b.x, b.y);
          ctx.stroke();
        }
      }
    }
  }

  function animate() {
    ctx.clearRect(0, 0, width, height);
    const t = Date.now() * 0.001;

    drawConstellations();

    for (const s of stars) {
      const tw = 0.25 + 0.75 * (0.5 + 0.5 * Math.sin(t * s.speed * 100 + s.phase));
      ctx.beginPath();
      ctx.arc(s.x, s.y, s.radius, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(${s.color},${tw * (s.isBright ? 0.95 : 0.72)})`;
      ctx.fill();

      if (s.isBright) {
        const glow = s.radius * 4.5;
        const g = ctx.createRadialGradient(s.x, s.y, 0, s.x, s.y, glow);
        g.addColorStop(0, `rgba(${s.color},${tw * 0.35})`);
        g.addColorStop(1, "rgba(0,0,0,0)");
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.arc(s.x, s.y, glow, 0, Math.PI * 2);
        ctx.fill();

        if (tw > 0.65) {
          const arm = s.radius * 3.8 * tw;
          ctx.strokeStyle = `rgba(255, 248, 225, ${tw * 0.45})`;
          ctx.lineWidth = 0.7;
          ctx.beginPath();
          ctx.moveTo(s.x - arm, s.y);
          ctx.lineTo(s.x + arm, s.y);
          ctx.moveTo(s.x, s.y - arm);
          ctx.lineTo(s.x, s.y + arm);
          ctx.stroke();
        }
      }
    }

    for (const d of dust) {
      d.x += d.vx;
      d.y += d.vy;
      if (d.y < -10) {
        d.y = height + 10;
        d.x = Math.random() * width;
      }
      if (d.x < -10) d.x = width + 10;
      if (d.x > width + 10) d.x = -10;
      const pulse = 0.5 + 0.5 * Math.sin(t * 1.4 + d.phase);
      ctx.beginPath();
      ctx.arc(d.x, d.y, d.r, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(255, 232, 170, ${d.alpha * pulse})`;
      ctx.fill();
    }

    if (Math.random() < 0.004 && shootingStars.length < 2) {
      spawnShootingStar();
    }
    for (let i = shootingStars.length - 1; i >= 0; i--) {
      const ss = shootingStars[i];
      ss.x += ss.vx;
      ss.y += ss.vy;
      ss.alpha -= 0.016;
      if (ss.alpha <= 0) {
        shootingStars.splice(i, 1);
        continue;
      }
      const grad = ctx.createLinearGradient(
        ss.x,
        ss.y,
        ss.x - ss.len,
        ss.y - ss.len * (ss.vy / ss.vx)
      );
      grad.addColorStop(0, `rgba(255, 248, 220, ${ss.alpha})`);
      grad.addColorStop(1, "rgba(255, 248, 220, 0)");
      ctx.strokeStyle = grad;
      ctx.lineWidth = 1.8;
      ctx.beginPath();
      ctx.moveTo(ss.x, ss.y);
      ctx.lineTo(ss.x - ss.len, ss.y - ss.len * (ss.vy / ss.vx));
      ctx.stroke();
    }

    for (let i = fireworks.length - 1; i >= 0; i--) {
      const p = fireworks[i];
      p.x += p.vx;
      p.y += p.vy;
      p.vy += 0.035;
      p.vx *= 0.985;
      p.alpha -= p.decay;
      if (p.alpha <= 0) {
        fireworks.splice(i, 1);
        continue;
      }
      ctx.globalAlpha = p.alpha;
      ctx.strokeStyle = p.color;
      ctx.lineWidth = p.size * 0.75;
      ctx.beginPath();
      ctx.moveTo(p.x, p.y);
      ctx.lineTo(p.x - p.vx * 2.2, p.y - p.vy * 2.2);
      ctx.stroke();

      ctx.fillStyle = p.color;
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
      ctx.fill();
      ctx.globalAlpha = 1;
    }
    requestAnimationFrame(animate);
  }

  window.addEventListener("resize", resize);
  resize();
  animate();

  return { triggerCelebrationBurst };
}
