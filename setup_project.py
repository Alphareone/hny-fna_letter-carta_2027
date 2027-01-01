"""
Generador automático de estructura modular para:
hny-fna_letter-carta_2027 (Carta Secreta de Año Nuevo 2027)

Tecnologías gratuitas y modernas (Zero-Build para GitHub Pages):
  - HTML5 Semántico
  - CSS3 Moderno (Variables CSS, backdrop-filter, prefers-reduced-motion)
  - JavaScript ES Modules (import/export nativo)

Uso:
  python setup_project.py
  python setup_project.py --force   (para sobrescribir archivos existentes)
"""

import sys
from pathlib import Path

BASE_DIR = Path.cwd()
FORCE = "--force" in sys.argv

DIRS = [
    "assets/img",
    "assets/css",
    "assets/js",
]

FILES = {
    "index.html": """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="description" content="Un mensaje secreto que se abre a medianoche de Año Nuevo 2027." />
  <title>Un Mensaje Secreto para 2027 ❤️</title>

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@400;700&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Inter:wght@300;400;500;600&family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet" />

  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          fontFamily: {
            serif: ['"Playfair Display"', 'Georgia', 'serif'],
            parchment: ['"Cormorant Garamond"', 'Georgia', 'serif'],
            fantasy: ['"Cinzel Decorative"', '"Playfair Display"', 'serif'],
            sans: ['"Inter"', 'sans-serif'],
          },
          colors: {
            champagne: '#F5E1B5',
            gold: { light: '#FBF0D1', DEFAULT: '#D4AF37', dark: '#9E7D23' },
            midnight: '#060914',
            roseSoft: '#E8A4B8',
          }
        }
      }
    };
  </script>

  <link rel="stylesheet" href="assets/css/styles.css" />
  <script type="module" src="assets/js/main.js" defer></script>
</head>
<body class="font-sans antialiased relative flex flex-col justify-between selection:bg-amber-300/30 selection:text-amber-100">
  <div class="noise-overlay" aria-hidden="true"></div>
  <canvas id="bg-canvas" class="fixed inset-0 w-full h-full pointer-events-none z-0" aria-hidden="true"></canvas>

  <main class="relative z-10 flex-grow flex flex-col items-center justify-center w-full px-3 sm:px-6 py-8 sm:py-12">
    <!-- Pantalla 1: Candado -->
    <section id="screen-locked" class="screen-transition flex flex-col items-center text-center max-w-xl w-full mx-auto">
      <div class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full glass-card mb-6">
        <span class="w-1.5 h-1.5 rounded-full bg-amber-300 animate-pulse"></span>
        <span class="text-xs tracking-[0.22em] uppercase text-champagne/90 font-medium">1 de enero de 2027 · 00:00</span>
      </div>

      <div class="relative flex items-center justify-center mb-6 sm:mb-8">
        <div class="orbital-ring absolute w-56 h-56 sm:w-64 sm:h-64 rounded-full border border-dashed border-amber-200/15 pointer-events-none"></div>
        <div id="golden-burst" class="absolute w-44 h-44 rounded-full bg-gradient-to-r from-amber-200/80 via-yellow-100/60 to-transparent blur-xl opacity-0 pointer-events-none"></div>
        <svg id="padlock-svg" class="w-48 h-56 sm:w-56 sm:h-64 lock-breathing cursor-default select-none" viewBox="0 0 200 240" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Candado dorado en forma de corazón">
          <defs>
            <linearGradient id="goldMetal" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#FFF2CC" />
              <stop offset="28%" stop-color="#E5C068" />
              <stop offset="55%" stop-color="#C4962C" />
              <stop offset="82%" stop-color="#F2D78E" />
              <stop offset="100%" stop-color="#8C6715" />
            </linearGradient>
          </defs>
          <g id="lock-shackle">
            <path d="M64 108 V66 C64 38 136 38 136 66 V108" stroke="url(#goldMetal)" stroke-width="16" stroke-linecap="round" fill="none" />
          </g>
          <g id="lock-body">
            <path d="M100 220 C52 192 26 154 26 118 C26 94 46 80 72 80 C84 80 94 86 100 94 C106 86 116 80 128 80 C154 80 174 94 174 118 C174 154 148 192 100 220 Z" fill="url(#goldMetal)" stroke="#FFF5D6" stroke-opacity="0.55" stroke-width="1.5" />
            <circle cx="100" cy="136" r="10.5" fill="#1C1406" stroke="#F7E3AA" stroke-width="1.5" />
            <path d="M94.5 142 L91.5 168 H108.5 L105.5 142 Z" fill="#1C1406" stroke="#F7E3AA" stroke-width="1.3" stroke-linejoin="round" />
          </g>
        </svg>
      </div>

      <h1 class="font-serif text-3xl sm:text-4xl font-semibold text-gold-gradient leading-tight mb-3">
        Un mensaje secreto para comenzar el 2027 juntos
      </h1>
      <p class="text-sm sm:text-base text-champagne/80 font-light max-w-md mb-8">
        Este candado guarda algo muy especial para ti. Se abrirá exactamente con las campanadas de medianoche.
      </p>

      <div id="countdown-container" class="grid grid-cols-4 gap-2.5 sm:gap-4 w-full max-w-md mb-6" aria-live="polite">
        <div class="glass-card rounded-2xl py-3.5 sm:py-4 px-2 flex flex-col items-center">
          <span id="days" class="text-2xl sm:text-4xl font-semibold text-amber-50 tabular-nums">00</span>
          <span class="text-[10px] sm:text-xs uppercase tracking-widest text-champagne/70 mt-1">Días</span>
        </div>
        <div class="glass-card rounded-2xl py-3.5 sm:py-4 px-2 flex flex-col items-center">
          <span id="hours" class="text-2xl sm:text-4xl font-semibold text-amber-50 tabular-nums">00</span>
          <span class="text-[10px] sm:text-xs uppercase tracking-widest text-champagne/70 mt-1">Horas</span>
        </div>
        <div class="glass-card rounded-2xl py-3.5 sm:py-4 px-2 flex flex-col items-center">
          <span id="minutes" class="text-2xl sm:text-4xl font-semibold text-amber-50 tabular-nums">00</span>
          <span class="text-[10px] sm:text-xs uppercase tracking-widest text-champagne/70 mt-1">Min</span>
        </div>
        <div class="glass-card rounded-2xl py-3.5 sm:py-4 px-2 flex flex-col items-center">
          <span id="seconds" class="text-2xl sm:text-4xl font-semibold text-amber-200 tabular-nums">00</span>
          <span class="text-[10px] sm:text-xs uppercase tracking-widest text-champagne/70 mt-1">Seg</span>
        </div>
      </div>

      <div id="open-letter-wrapper" class="hidden opacity-0 transition-opacity duration-700 mt-2">
        <button id="btn-open-letter" class="btn-shimmer inline-flex items-center gap-3 px-8 py-3.5 rounded-full bg-gradient-to-r from-amber-200 via-yellow-400 to-amber-300 text-midnight font-semibold text-base shadow-[0_0_30px_rgba(212,175,55,0.5)] hover:scale-[1.03] active:scale-95 transition-all cursor-pointer">
          <span>Abrir mi carta</span>
        </button>
      </div>
    </section>

    <!-- Pantalla 2: Pergamino de Fantasía Completo y Responsivo -->
    <section id="screen-unlocked" class="hidden opacity-0 translate-y-6 screen-transition flex-col items-center text-center max-w-2xl w-full mx-auto">
      <div class="mb-5 sm:mb-7">
        <p class="text-[11px] sm:text-xs uppercase tracking-[0.28em] text-roseSoft/90 mb-1.5">Bienvenido el nuevo año</p>
        <h2 class="font-fantasy text-2xl sm:text-4xl md:text-5xl font-bold text-gold-gradient leading-tight">
          ¡Feliz Año Nuevo 2027!
        </h2>
      </div>

      <!-- Pergamino antiguo de fantasía: visible completo y adaptable -->
      <div id="scroll-stage" class="scroll-stage w-full max-w-[36rem] mx-auto relative">
        <!-- Rodillo superior antiguo -->
        <div class="scroll-roller scroll-roller-top" aria-hidden="true"></div>

        <!-- Cuerpo desenrollable sin recortes -->
        <div class="scroll-viewport">
          <div class="scroll-content">
            <article id="letter-parchment" class="parchment-paper text-left relative">
              <!-- Textura SVG de fibras de papel antiguo -->
              <div class="parchment-grain" aria-hidden="true"></div>
              <!-- Doble marco ornamental -->
              <div class="parchment-frame" aria-hidden="true">
                <span class="corner corner-tl">✦</span>
                <span class="corner corner-tr">✦</span>
                <span class="corner corner-bl">✦</span>
                <span class="corner corner-br">✦</span>
              </div>

              <div class="relative z-10 parchment-inner">
                <div class="text-center mb-4 sm:mb-6">
                  <span class="inline-block text-amber-800/75 text-lg sm:text-xl select-none">❦</span>
                  <p class="font-parchment italic text-[#6d4f28] text-xs sm:text-sm tracking-[0.18em] uppercase mt-0.5">1 de enero de 2027</p>
                </div>

                <h3 class="font-parchment text-2xl sm:text-[1.75rem] font-bold text-[#3f2610] mb-3 sm:mb-4">Hola, mi vida bella,</h3>

                <div class="parchment-body font-parchment text-[#3a2512] space-y-3 sm:space-y-4">
                  <p>
                    Espero de corazón que la esté pasando muy bien; sé que hoy le tocó trabajar y quizás esté algo cansada, pero aun así quiero que sepa cuánto la admiro y lo orgulloso que estoy de usted.
                  </p>
                  <p>
                    Hoy iniciamos una nueva etapa donde su constancia y dedicación rendirán sus frutos. Valoro inmensamente cómo lucha cada día por su independencia, y juntos decretamos nuestro futuro: son muchas las metas que quiero concretar este año, y la verdad es que deseo cumplir cada una de ellas junto a usted. Seguiremos avanzando con fuerza hasta alcanzar todo lo que anhelamos, dándolo todo por ese hogar propio que construiremos para ambos.
                  </p>
                  <p>
                    Dejemos atrás aquello que nos opaca, porque este año vamos a brillar juntos; y quizás, en un par de años no muy lejanos, podamos celebrarlo en nuestro espacio, rodeados de amigos y seres queridos que sumen y nos impulsen a ser mejores.
                  </p>
                </div>

                <div class="mt-6 sm:mt-8 pt-4 border-t border-[#7a5422]/25 flex items-end justify-between gap-4">
                  <!-- Sello de lacre artesanal -->
                  <div class="wax-seal shrink-0" aria-hidden="true">
                    <span>♥</span>
                  </div>

                  <div class="text-right font-parchment italic text-[15px] sm:text-[18px] leading-snug text-[#3f2610]">
                    <p>Con todo mi amor, cariño y afecto,</p>
                    <p>Siempre suyo,</p>
                    <p class="font-fantasy font-bold text-[#6e3a10] text-lg sm:text-xl mt-1 not-italic tracking-wide">Alfred</p>
                  </div>
                </div>
              </div>
            </article>
          </div>
        </div>

        <!-- Rodillo inferior antiguo -->
        <div class="scroll-roller scroll-roller-bottom" aria-hidden="true"></div>
      </div>

      <div class="flex flex-wrap items-center justify-center gap-3 mt-7">
        <button id="btn-more-fireworks" class="px-5 py-2.5 rounded-full glass-card text-xs sm:text-sm text-champagne hover:bg-amber-200/10 transition cursor-pointer">
          ✨ Más estrellas doradas
        </button>
        <button id="btn-relock-from-letter" class="px-5 py-2.5 rounded-full border border-white/10 text-xs sm:text-sm text-white/60 hover:text-white/90 hover:bg-white/5 transition cursor-pointer">
          Volver al candado
        </button>
      </div>
    </section>
  </main>

  <footer class="relative z-10 w-full px-4 py-5 flex items-center justify-center text-[11px] tracking-[0.18em] uppercase text-white/30">
    <span>Hecho con amor · 2027</span>
  </footer>
</body>
</html>
""",

    "assets/css/styles.css": """:root {
  --color-gold: #D4AF37;
  --color-champagne: #F5E1B5;
  --color-midnight: #060914;
  --glass-border: rgba(212, 175, 55, 0.25);
}

body {
  background:
    radial-gradient(ellipse at 18% 22%, rgba(92, 62, 168, 0.22) 0%, transparent 48%),
    radial-gradient(ellipse at 82% 18%, rgba(212, 175, 55, 0.14) 0%, transparent 44%),
    radial-gradient(ellipse at 50% 80%, rgba(28, 74, 128, 0.24) 0%, transparent 52%),
    radial-gradient(ellipse at bottom, #0d1430 0%, #050814 58%, #020309 100%);
  color: #FDF8F0;
  overflow-x: hidden;
  min-height: 100dvh;
}

.noise-overlay {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 1;
  opacity: 0.03;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='1'/%3E%3C/svg%3E");
}

@keyframes floatGlow {
  0%, 100% { transform: translateY(0px); filter: drop-shadow(0 0 18px rgba(212, 175, 55, 0.35)); }
  50% { transform: translateY(-8px); filter: drop-shadow(0 0 38px rgba(245, 225, 181, 0.68)); }
}

@keyframes spinSlow {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

@keyframes shimmerSweep {
  0% { transform: translateX(-120%) skewX(-20deg); }
  100% { transform: translateX(220%) skewX(-20deg); }
}

.btn-shimmer {
  position: relative;
  overflow: hidden;
}

.btn-shimmer::after {
  content: "";
  position: absolute;
  inset: 0;
  width: 45%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.55), transparent);
  transform: translateX(-120%) skewX(-20deg);
  animation: shimmerSweep 3.8s ease-in-out infinite;
}

.orbital-ring { animation: spinSlow 28s linear infinite; }
.lock-breathing { animation: floatGlow 4.2s ease-in-out infinite; }

#lock-shackle {
  transform-origin: 122px 108px;
  transition: transform 1.2s cubic-bezier(0.34, 1.56, 0.64, 1), filter 0.8s ease;
}

.lock-unlocked #lock-shackle { transform: translateY(-20px) rotate(26deg); }
.lock-unlocked #lock-body { filter: drop-shadow(0 0 42px rgba(251, 240, 209, 0.95)); }

@keyframes goldenBurst {
  0% { transform: scale(0.35); opacity: 0; }
  35% { opacity: 0.95; }
  100% { transform: scale(3.1); opacity: 0; }
}

.burst-active { animation: goldenBurst 1.4s cubic-bezier(0.16, 1, 0.3, 1) forwards; }

@keyframes digitPop {
  0% { transform: scale(1.09); color: #FFF5D6; }
  100% { transform: scale(1); }
}

.digit-pop { animation: digitPop 0.28s ease-out; }

.glass-card {
  background: linear-gradient(145deg, rgba(255, 248, 232, 0.06), rgba(255, 248, 232, 0.02));
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid var(--glass-border);
  box-shadow: 0 10px 34px rgba(0, 0, 0, 0.48), inset 0 1px 0 rgba(255, 255, 255, 0.1);
}

/* ==========================================
   PERGAMINO ANTIGUO DE FANTASÍA (COMPLETO)
   ========================================== */
.scroll-stage {
  position: relative;
  filter:
    drop-shadow(0 28px 55px rgba(0, 0, 0, 0.78))
    drop-shadow(0 0 36px rgba(212, 175, 55, 0.22));
  transition: transform 0.6s ease;
}

.scroll-roller {
  position: relative;
  z-index: 4;
  height: 18px;
  width: 105%;
  margin-left: -2.5%;
  border-radius: 9999px;
  background: linear-gradient(
    180deg,
    #fff0c2 0%,
    #cfa04b 24%,
    #704917 62%,
    #3d2409 86%,
    #b58734 100%
  );
  box-shadow:
    0 8px 20px rgba(0, 0, 0, 0.72),
    inset 0 2px 3px rgba(255, 245, 210, 0.55);
}

.scroll-roller::before,
.scroll-roller::after {
  content: "";
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 16px;
  height: 26px;
  border-radius: 5px;
  background: linear-gradient(180deg, #f5d896 0%, #9c6f21 48%, #3c2208 88%, #7d5618 100%);
  box-shadow: 0 3px 8px rgba(0, 0, 0, 0.7);
}

.scroll-roller::before { left: -7px; }
.scroll-roller::after  { right: -7px; }

/* Desenrollado fluido mostrando TODO el pergamino sin scroll interno */
.scroll-viewport {
  position: relative;
  z-index: 2;
  overflow: hidden;
  max-height: 0;
  opacity: 0;
  margin-top: -3px;
  margin-bottom: -3px;
  transition:
    max-height 1.5s cubic-bezier(0.22, 1, 0.36, 1),
    opacity 0.9s ease 0.12s;
}

.scroll-content {
  transform: translateY(-16px) scaleY(0.96);
  transform-origin: top center;
  transition: transform 1.45s cubic-bezier(0.22, 1, 0.36, 1);
}

.scroll-stage.is-open .scroll-viewport {
  max-height: 2000px; /* Permite que todo el texto sea visible sin recortes */
  opacity: 1;
}

.scroll-stage.is-open .scroll-content {
  transform: translateY(0) scaleY(1);
}

.parchment-paper {
  position: relative;
  overflow: hidden;
  background:
    radial-gradient(ellipse at 16% 10%, rgba(255, 251, 238, 0.85) 0%, transparent 48%),
    radial-gradient(ellipse at 86% 84%, rgba(168, 122, 54, 0.24) 0%, transparent 50%),
    radial-gradient(ellipse at 50% 50%, rgba(246, 231, 196, 0.92) 40%, rgba(204, 169, 108, 0.95) 100%),
    linear-gradient(180deg, #ead6ac 0%, #f5e6c4 18%, #f1dfb7 82%, #dec28f 100%);
  border-left: 2px solid rgba(110, 72, 24, 0.45);
  border-right: 2px solid rgba(110, 72, 24, 0.45);
  box-shadow:
    inset 0 24px 36px -18px rgba(82, 48, 12, 0.58),
    inset 0 -24px 36px -18px rgba(82, 48, 12, 0.58),
    inset 18px 0 32px -18px rgba(102, 62, 18, 0.42),
    inset -18px 0 32px -18px rgba(102, 62, 18, 0.42);
}

/* Textura de fibras de papel antiguo */
.parchment-grain {
  position: absolute;
  inset: 0;
  pointer-events: none;
  opacity: 0.22;
  mix-blend-mode: multiply;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 240 240' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='p'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.04 0.16' numOctaves='4' seed='7'/%3E%3CfeColorMatrix type='matrix' values='0.9 0 0 0 0.1  0 0.78 0 0 0.08  0 0 0.55 0 0.04  0 0 0 0.45 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23p)'/%3E%3C/svg%3E");
}

/* Doble marco ornamental con esquinas doradas */
.parchment-frame {
  position: absolute;
  inset: 12px;
  border: 1px solid rgba(118, 78, 24, 0.42);
  outline: 1px solid rgba(118, 78, 24, 0.2);
  outline-offset: -5px;
  pointer-events: none;
}

.parchment-frame .corner {
  position: absolute;
  font-size: 11px;
  color: rgba(122, 80, 22, 0.65);
  line-height: 1;
}
.corner-tl { top: -6px; left: -4px; }
.corner-tr { top: -6px; right: -4px; }
.corner-bl { bottom: -6px; left: -4px; }
.corner-br { bottom: -6px; right: -4px; }

.parchment-inner {
  padding: clamp(1.75rem, 4.5vw, 3rem) clamp(1.5rem, 5vw, 3.25rem);
}

.parchment-body {
  font-size: clamp(1rem, 2.3vw, 1.18rem);
  line-height: 1.72;
  font-weight: 500;
}

/* Sello de lacre carmesí/dorado artesanal */
.wax-seal {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: rgba(255, 226, 178, 0.9);
  font-size: 18px;
  background: radial-gradient(circle at 32% 30%, #b8333a 0%, #7d191e 55%, #470a0d 100%);
  box-shadow:
    inset 0 2px 4px rgba(255, 190, 170, 0.35),
    inset 0 -3px 6px rgba(30, 0, 0, 0.6),
    0 4px 10px rgba(48, 20, 6, 0.48);
  border: 2px solid rgba(158, 114, 52, 0.35);
  transform: rotate(-8deg);
}

@keyframes scrollFloat {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-4px); }
}

.scroll-stage.is-open {
  animation: scrollFloat 6.5s ease-in-out 1.6s infinite;
}

.text-gold-gradient {
  background: linear-gradient(135deg, #FFF5DC 0%, #E5C169 45%, #B88B28 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.screen-transition {
  transition: opacity 0.8s cubic-bezier(0.22, 1, 0.36, 1), transform 0.8s cubic-bezier(0.22, 1, 0.36, 1);
}

@media (prefers-reduced-motion: reduce) {
  .lock-breathing, .orbital-ring, .btn-shimmer::after, .scroll-stage.is-open {
    animation: none !important;
  }
}
""",

    "assets/js/config.js": """/**
 * Configuración central de la aplicación.
 * Edita únicamente este archivo para cambiar la fecha objetivo.
 */
export const CONFIG = Object.freeze({
  TARGET_ISO: "2027-01-01T00:00:00-03:00", // Hora de Chile (UTC-3)
});
""",

    "assets/js/canvas.js": """/**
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

    // Estrellas con destellos suaves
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
      }
    }

    // Polvo estelar dorado ascendente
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

    // Estrellas fugaces ocasionales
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

    // Fuegos artificiales dorados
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
""",

    "assets/js/main.js": """import { CONFIG } from "./config.js";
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
""",

    "README.md": """# Carta Secreta de Año Nuevo 2027 ❤️

Aplicación web estática modular lista para **GitHub Pages**.

## Estructura
```
.
├── index.html
├── assets/
│   ├── css/
│   │   └── styles.css
│   ├── js/
│   │   ├── config.js
│   │   ├── canvas.js
│   │   └── main.js
│   └── img/
│       └── carta.jpg   # Coloca aquí la imagen de tu carta
├── .gitignore
└── README.md
```

## Cómo publicar en GitHub Pages
1. Guarda tu imagen en `assets/img/carta.jpg`.
2. Sube los cambios:
   ```bash
   git add .
   git commit -m "feat: estructura modular carta 2027"
   git push -u origin main
   ```
3. En GitHub: **Settings → Pages → Deploy from a branch (`main` / `/root`)**.
""",

    ".gitignore": """.DS_Store
Thumbs.db
__pycache__/
*.pyc
.vscode/
.env
""",
}


def main():
    print(f"Generando proyecto modular en: {BASE_DIR}\n")
    for d in DIRS:
        path = BASE_DIR / d
        path.mkdir(parents=True, exist_ok=True)
        print(f"[OK] Carpeta lista: {d}/")

    for rel_path, content in FILES.items():
        file_path = BASE_DIR / rel_path
        if file_path.exists() and not FORCE:
            print(f"[SKIP] Ya existe (usa --force para sobrescribir): {rel_path}")
            continue
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(content.strip() + "\n", encoding="utf-8")
        print(f"[OK] Archivo creado: {rel_path}")

    print("\nListo. Solo coloca tu imagen en assets/img/carta.jpg y sube los cambios a GitHub.")


if __name__ == "__main__":
    main()