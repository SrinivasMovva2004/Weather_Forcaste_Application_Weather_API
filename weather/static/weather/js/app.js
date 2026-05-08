/* ─── SkyPulse Weather · app.js ─── */

// ── Floating particles ──
(function createParticles() {
  const container = document.getElementById('particles');
  if (!container) return;
  const count = window.innerWidth < 600 ? 18 : 35;
  for (let i = 0; i < count; i++) {
    const p = document.createElement('div');
    p.className = 'particle';
    const size = Math.random() * 3 + 1;
    p.style.cssText = `
      width: ${size}px;
      height: ${size}px;
      left: ${Math.random() * 100}%;
      top: ${Math.random() * 100}%;
      opacity: ${Math.random() * 0.5 + 0.1};
      animation-duration: ${Math.random() * 15 + 10}s;
      animation-delay: -${Math.random() * 15}s;
    `;
    container.appendChild(p);
  }
})();

// ── Search input: clear on escape ──
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') {
    const input = document.querySelector('.search-input');
    if (input && document.activeElement === input) {
      input.value = '';
      input.blur();
    }
  }
});

// ── Auto-focus search on '/' key ──
document.addEventListener('keydown', (e) => {
  if (e.key === '/' && document.activeElement.tagName !== 'INPUT') {
    e.preventDefault();
    const input = document.querySelector('.search-input');
    if (input) input.focus();
  }
});

// ── Stat bar animation on intersection ──
(function animateBars() {
  const bars = document.querySelectorAll('.stat-fill');
  if (!bars.length) return;
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const el = entry.target;
        const width = el.style.width;
        el.style.width = '0%';
        setTimeout(() => { el.style.width = width; }, 100);
        observer.unobserve(el);
      }
    });
  }, { threshold: 0.3 });
  bars.forEach(bar => observer.observe(bar));
})();

// ── Card staggered fade-in ──
(function staggerCards() {
  const cards = document.querySelectorAll('.stat-card');
  cards.forEach((card, i) => {
    card.style.opacity = '0';
    card.style.transform = 'translateY(20px)';
    card.style.transition = `opacity 0.5s ease ${i * 0.06}s, transform 0.5s ease ${i * 0.06}s`;
    setTimeout(() => {
      card.style.opacity = '1';
      card.style.transform = 'translateY(0)';
    }, 100 + i * 60);
  });
})();

// ── Temperature display: click to toggle °C / °F ──
(function tempToggle() {
  const tempEl = document.querySelector('.temp-number');
  const unitEl = document.querySelector('.temp-unit');
  const feelsEl = document.querySelector('.feels-like');
  const dailyHighs = document.querySelectorAll('.temp-high');
  const dailyLows = document.querySelectorAll('.temp-low');
  const hourlyTemps = document.querySelectorAll('.hourly-temp');
  const unitBadge = document.querySelector('.units-badge');
  const statValues = document.querySelectorAll('.stat-value');

  if (!tempEl || !unitEl) return;

  let isCelsius = true;
  const toF = c => Math.round(c * 9 / 5 + 32);
  const toC = f => Math.round((f - 32) * 5 / 9);

  const originalTemp = parseInt(tempEl.textContent);
  const getDataTemps = () => {
    const data = {};
    [dailyHighs, dailyLows, hourlyTemps].forEach(els => {
      els.forEach(el => {
        if (!el.dataset.celsius) el.dataset.celsius = parseInt(el.textContent);
      });
    });
    return data;
  };
  getDataTemps();

  const toggleUnit = () => {
    isCelsius = !isCelsius;
    const currentTemp = parseInt(tempEl.textContent);

    if (isCelsius) {
      tempEl.textContent = toC(currentTemp);
      unitEl.textContent = '°C';
      unitBadge.textContent = '°C';
    } else {
      tempEl.textContent = toF(parseInt(tempEl.dataset.celsius || currentTemp));
      unitEl.textContent = '°F';
      unitBadge.textContent = '°F';
    }

    if (!tempEl.dataset.celsius) tempEl.dataset.celsius = originalTemp;

    [dailyHighs, dailyLows, hourlyTemps].forEach(els => {
      els.forEach(el => {
        const c = parseInt(el.dataset.celsius);
        el.textContent = isCelsius ? `${c}°` : `${toF(c)}°`;
        if (!isCelsius && !el.dataset.celsius) el.dataset.celsius = c;
      });
    });

    // Pulse animation
    tempEl.style.transform = 'scale(1.05)';
    setTimeout(() => { tempEl.style.transform = 'scale(1)'; }, 200);
  };

  tempEl.style.cursor = 'pointer';
  unitEl.style.cursor = 'pointer';
  unitBadge.style.cursor = 'pointer';
  tempEl.dataset.celsius = originalTemp;

  tempEl.addEventListener('click', toggleUnit);
  unitEl.addEventListener('click', toggleUnit);
  unitBadge.addEventListener('click', toggleUnit);
  unitBadge.title = 'Click to toggle °C / °F';
})();

// ── Hourly scroll: arrow keys ──
(function hourlyKeyScroll() {
  const scroll = document.querySelector('.hourly-scroll');
  if (!scroll) return;
  scroll.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight') scroll.scrollBy({ left: 100, behavior: 'smooth' });
    if (e.key === 'ArrowLeft') scroll.scrollBy({ left: -100, behavior: 'smooth' });
  });
})();

console.log('%c⛅ SkyPulse Weather', 'font-size:18px; font-weight:bold; color:#60a5fa;');
console.log('Press / to focus search · Click temperature to toggle °C / °F');
