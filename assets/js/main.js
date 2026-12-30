import { CONFIG } from "./config.js";
import { createBackgroundEffects } from "./canvas.js";

const TARGET_DATE = new Date(CONFIG.TARGET_ISO).getTime();
let isUnlocked = false;
let lastSecond = null;
let countdownInterval = null;
let musicFadeTimer = null;
let musicMuted = false;

const TARGET_VOLUME = 0.22; // Volumen bajo y suave (0.0 a 1.0)

const el = {
  canvas: document.getElementById("bg-canvas"),
  screenLocked: document.getElementById("screen-locked"),
  screenUnlocked: document.getElementById("screen-unlocked"),
  padlockSvg: document.getElementById("padlock-svg"),
  goldenBurst: document.getElementById("golden-burst"),
  openLetterWrapper: document.getElementById("open-letter-wrapper"),
  btnOpenLetter: document.getElementById("btn-open-letter"),
  btnPreviewUnlock: document.getElementById("btn-preview-unlock"), // [BORRAR ANTES DE ENVIAR]
  days: document.getElementById("days"),
  hours: document.getElementById("hours"),
  minutes: document.getElementById("minutes"),
  seconds: document.getElementById("seconds"),
  scrollStage: document.getElementById("scroll-stage"),
  memoriesSection: document.getElementById("memories-section"),
  btnToggleMemories: document.getElementById("btn-toggle-memories"),
  btnToggleMusic: document.getElementById("btn-toggle-music"),
  bgMusic: document.getElementById("bg-music"),
  btnRelock: document.getElementById("btn-relock-from-letter"),
};

const { triggerCelebrationBurst } = createBackgroundEffects(el.canvas);
const memoryCards = Array.from(document.querySelectorAll(".memory-card"));
let memoriesVisible = false;

const padZero = (n) => String(Math.max(0, n)).padStart(2, "0");

function fadeAudioTo(targetVol, durationMs = 1400, onDone = null) {
  if (!el.bgMusic) return;
  clearInterval(musicFadeTimer);
  const startVol = el.bgMusic.volume;
  const steps = 28;
  const stepTime = durationMs / steps;
  let currentStep = 0;

  musicFadeTimer = setInterval(() => {
    currentStep++;
    const progress = currentStep / steps;
    const nextVol = startVol + (targetVol - startVol) * progress;
    el.bgMusic.volume = Math.min(1, Math.max(0, nextVol));

    if (currentStep >= steps) {
      clearInterval(musicFadeTimer);
      if (onDone) onDone();
    }
  }, stepTime);
}

function startMemoriesMusic() {
  if (!el.bgMusic || musicMuted) return;
  el.bgMusic.volume = 0;
  el.bgMusic
    .play()
    .then(() => {
      fadeAudioTo(TARGET_VOLUME, 1800);
      if (el.btnToggleMusic) {
        el.btnToggleMusic.classList.remove("hidden");
        el.btnToggleMusic.textContent = "♫ Estar contigo · Silenciar";
        el.btnToggleMusic.setAttribute("aria-pressed", "false");
      }
    })
    .catch(() => {});
}

function stopMemoriesMusic() {
  if (!el.bgMusic) return;
  fadeAudioTo(0, 700, () => {
    el.bgMusic.pause();
  });
}

function toggleMusicMute() {
  if (!el.bgMusic) return;
  musicMuted = !musicMuted;
  if (musicMuted) {
    fadeAudioTo(0, 400, () => el.bgMusic.pause());
    el.btnToggleMusic.textContent = "♫ Estar contigo · Activar";
    el.btnToggleMusic.setAttribute("aria-pressed", "true");
  } else {
    el.bgMusic.play().then(() => fadeAudioTo(TARGET_VOLUME, 600)).catch(() => {});
    el.btnToggleMusic.textContent = "♫ Estar contigo · Silenciar";
    el.btnToggleMusic.setAttribute("aria-pressed", "false");
  }
}

function unlockPadlockSequence() {
  if (isUnlocked) return;
  isUnlocked = true;
  clearInterval(countdownInterval);

  el.padlockSvg.classList.add("lock-unlocked");
  el.goldenBurst.classList.remove("burst-active");
  void el.goldenBurst.offsetWidth;
  el.goldenBurst.classList.add("burst-active");

  triggerCelebrationBurst();

  setTimeout(() => {
    el.openLetterWrapper.classList.remove("hidden");
    requestAnimationFrame(() => {
      el.openLetterWrapper.classList.remove("opacity-0");
    });
  }, 650);
}

function showLetterScreen() {
  el.screenLocked.classList.add("opacity-0", "pointer-events-none");
  setTimeout(() => {
    el.screenLocked.classList.add("hidden");
    el.screenUnlocked.classList.remove("hidden");
    requestAnimationFrame(() => {
      el.screenUnlocked.classList.remove("opacity-0", "translate-y-6");
      el.scrollStage.classList.add("is-open");
      triggerCelebrationBurst();
    });
  }, 450);
}

function toggleMemories() {
  memoriesVisible = !memoriesVisible;
  if (memoriesVisible) {
    el.memoriesSection.classList.remove("hidden");
    requestAnimationFrame(() => {
      el.memoriesSection.classList.remove("opacity-0", "translate-y-4");
      el.memoriesSection.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
    el.btnToggleMemories.textContent = "Ocultar recuerdos";
    startMemoriesMusic();
  } else {
    el.memoriesSection.classList.add("opacity-0", "translate-y-4");
    setTimeout(() => {
      if (!memoriesVisible) el.memoriesSection.classList.add("hidden");
    }, 450);
    el.btnToggleMemories.textContent = "Ver recuerdos";
    stopMemoriesMusic();
  }
}

function relockPadlock() {
  memoriesVisible = false;
  stopMemoriesMusic();
  if (el.btnToggleMusic) el.btnToggleMusic.classList.add("hidden");
  memoryCards.forEach((card) => {
    card.classList.remove("is-flipped");
    card.setAttribute("aria-pressed", "false");
  });
  el.memoriesSection.classList.add("hidden", "opacity-0", "translate-y-4");
  el.btnToggleMemories.textContent = "Ver recuerdos";
  el.scrollStage.classList.remove("is-open");
  el.screenUnlocked.classList.add("opacity-0", "translate-y-6");
  setTimeout(() => {
    el.screenUnlocked.classList.add("hidden");
    el.screenLocked.classList.remove("hidden", "pointer-events-none", "opacity-0");
  }, 450);
}

function updateCountdown() {
  if (isUnlocked) return;
  const diff = TARGET_DATE - Date.now();
  if (diff <= 0) {
    el.days.textContent = el.hours.textContent = el.minutes.textContent = el.seconds.textContent = "00";
    unlockPadlockSequence();
    return;
  }
  const d = Math.floor(diff / 86400000);
  const h = Math.floor((diff / 3600000) % 24);
  const m = Math.floor((diff / 60000) % 60);
  const s = Math.floor((diff / 1000) % 60);

  el.days.textContent = padZero(d);
  el.hours.textContent = padZero(h);
  el.minutes.textContent = padZero(m);
  el.seconds.textContent = padZero(s);

  if (lastSecond !== s) {
    lastSecond = s;
    el.seconds.classList.remove("digit-pop");
    void el.seconds.offsetWidth;
    el.seconds.classList.add("digit-pop");
  }
}

el.btnOpenLetter.addEventListener("click", showLetterScreen);
// [BORRAR ANTES DE ENVIAR]: Listener del botón de vista previa
if (el.btnPreviewUnlock) {
  el.btnPreviewUnlock.addEventListener("click", () => {
    el.btnPreviewUnlock.classList.add("hidden");
    unlockPadlockSequence();
  });
}
el.btnToggleMemories.addEventListener("click", toggleMemories);
if (el.btnToggleMusic) {
  el.btnToggleMusic.addEventListener("click", toggleMusicMute);
}
memoryCards.forEach((card) => {
  card.addEventListener("click", () => {
    const flipped = card.classList.toggle("is-flipped");
    card.setAttribute("aria-pressed", String(flipped));
  });
});
el.btnRelock.addEventListener("click", relockPadlock);

updateCountdown();
if (!isUnlocked) countdownInterval = setInterval(updateCountdown, 1000);
