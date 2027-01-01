import { CONFIG } from "./config.js";
import { createBackgroundEffects } from "./canvas.js";

const TARGET_DATE = new Date(CONFIG.TARGET_ISO).getTime();
let isUnlocked = false;
let lastSecond = null;
let countdownInterval = null;

const el = {
  canvas: document.getElementById("bg-canvas"),
  screenLocked: document.getElementById("screen-locked"),
  screenUnlocked: document.getElementById("screen-unlocked"),
  padlockSvg: document.getElementById("padlock-svg"),
  goldenBurst: document.getElementById("golden-burst"),
  openLetterWrapper: document.getElementById("open-letter-wrapper"),
  btnOpenLetter: document.getElementById("btn-open-letter"),
  days: document.getElementById("days"),
  hours: document.getElementById("hours"),
  minutes: document.getElementById("minutes"),
  seconds: document.getElementById("seconds"),
  scrollStage: document.getElementById("scroll-stage"),
  btnRelock: document.getElementById("btn-relock-from-letter"),
  btnFireworks: document.getElementById("btn-more-fireworks"),
};

const { triggerCelebrationBurst } = createBackgroundEffects(el.canvas);

const padZero = (n) => String(Math.max(0, n)).padStart(2, "0");

function unlockPadlockSequence() {
  if (isUnlocked) return;
  isUnlocked = true;
  clearInterval(countdownInterval);
  el.padlockSvg.classList.add("lock-unlocked");
  el.goldenBurst.classList.add("burst-active");
  triggerCelebrationBurst();
  el.openLetterWrapper.classList.remove("hidden");
  setTimeout(() => el.openLetterWrapper.classList.remove("opacity-0"), 50);
}

function showLetterScreen() {
  el.screenLocked.classList.add("opacity-0", "pointer-events-none");
  setTimeout(() => {
    el.screenLocked.classList.add("hidden");
    el.screenUnlocked.classList.remove("hidden");
    el.scrollStage.classList.remove("is-open");
    setTimeout(() => {
      el.screenUnlocked.classList.remove("opacity-0", "translate-y-6");
      // Inicia la animación fluida de desenrollado del pergamino
      requestAnimationFrame(() => el.scrollStage.classList.add("is-open"));
    }, 60);
  }, 400);
}

function relockPadlock() {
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
el.btnFireworks.addEventListener("click", triggerCelebrationBurst);
el.btnRelock.addEventListener("click", relockPadlock);

updateCountdown();
if (!isUnlocked) countdownInterval = setInterval(updateCountdown, 1000);
