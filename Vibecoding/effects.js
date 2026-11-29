/* =========================================================
   SugboDrive - effects.js (loaded on index.html and units.html)
   Makes the site feel alive. The matching styles are in section 14 of styles.css.
   1. Setup  2. Hero  3. Car cards  4. (removed)  5. Buttons
   6. Scroll reveal  7. Road  8. Start
   ========================================================= */

// 1. SETUP
// reduceMotion: the visitor asked their device for less motion, so we skip the effects.
// hasMouse: a real mouse is connected (not a phone), so cursor effects make sense.
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const hasMouse = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
const root = document.documentElement;
const clamp = (n, min, max) => Math.min(max, Math.max(min, n));

if (!reduceMotion) root.classList.add('fx');

// 2. HERO: the photo and headline lines shift against the cursor, a red glow follows it
function initHero() {
  const hero = document.querySelector('.hero');
  if (!hero) return;

  // tx/ty = where the cursor is (-0.5 to 0.5), cx/cy = where the movement has caught up to
  let tx = 0, ty = 0, cx = 0, cy = 0, frame = 0;

  function tick() {
    cx += (tx - cx) * 0.08; // the 0.08 makes the movement ease in smoothly
    cy += (ty - cy) * 0.08;
    hero.style.setProperty('--nx', cx.toFixed(4));
    hero.style.setProperty('--ny', cy.toFixed(4));
    const moving = Math.abs(tx - cx) > 0.001 || Math.abs(ty - cy) > 0.001;
    frame = moving ? requestAnimationFrame(tick) : 0;
  }
  const start = () => { if (!frame) frame = requestAnimationFrame(tick); };

  hero.addEventListener('pointermove', (event) => {
    if (event.pointerType !== 'mouse') return;
    const box = hero.getBoundingClientRect();
    const x = event.clientX - box.left;
    const y = event.clientY - box.top;
    hero.style.setProperty('--mx', `${x}px`);
    hero.style.setProperty('--my', `${y}px`);
    tx = x / box.width - 0.5;
    ty = y / box.height - 0.5;
    hero.classList.add('is-hover');
    start();
  });

  hero.addEventListener('pointerleave', () => {
    tx = 0;
    ty = 0;
    hero.classList.remove('is-hover');
    start();
  });
}

// 3. CAR CARDS: tilt toward the cursor (works for cards added later too, like the units page)
function initCardTilt() {
  let active = null;

  function reset() {
    if (!active) return;
    active.classList.remove('is-tilting');
    ['--rx', '--ry', '--gx', '--gy'].forEach((name) => active.style.removeProperty(name));
    active = null;
  }

  document.addEventListener('pointermove', (event) => {
    if (event.pointerType !== 'mouse' || !(event.target instanceof Element)) return;
    const card = event.target.closest('.card');
    if (card !== active) reset();
    if (!card) return;

    active = card;
    const box = card.getBoundingClientRect();
    const px = (event.clientX - box.left) / box.width;  // 0 to 1 across the card
    const py = (event.clientY - box.top) / box.height;  // 0 to 1 down the card
    card.style.setProperty('--rx', `${((0.5 - py) * 8).toFixed(2)}deg`);  // up to 4 degrees
    card.style.setProperty('--ry', `${((px - 0.5) * 10).toFixed(2)}deg`); // up to 5 degrees
    card.style.setProperty('--gx', `${(px * 100).toFixed(1)}%`);
    card.style.setProperty('--gy', `${(py * 100).toFixed(1)}%`);
    card.classList.add('is-tilting');
  });

  root.addEventListener('mouseleave', reset);
}

// 5. BUTTONS: the main buttons lean very slightly toward the cursor when it gets close
function initMagneticButtons() {
  const buttons = [...document.querySelectorAll('.hero .btn, .site-header .btn, .cta .btn')];
  if (!buttons.length) return;

  const RANGE = 40; // how many pixels around a button it starts to react

  function release() {
    buttons.forEach((button) => { button.style.translate = ''; });
  }

  document.addEventListener('pointermove', (event) => {
    if (event.pointerType !== 'mouse') return;
    buttons.forEach((button) => {
      const box = button.getBoundingClientRect();
      if (box.width === 0) return; // button is hidden (for example on mobile)
      const dx = event.clientX - (box.left + box.width / 2);
      const dy = event.clientY - (box.top + box.height / 2);
      const near = Math.abs(dx) < box.width / 2 + RANGE && Math.abs(dy) < box.height / 2 + RANGE;
      if (near) {
        button.style.translate = `${clamp(dx * 0.08, -4, 4)}px ${clamp(dy * 0.1, -3, 3)}px`;
      } else if (button.style.translate) {
        button.style.translate = '';
      }
    });
  });

  root.addEventListener('mouseleave', release);
}

// 6. SCROLL REVEAL: section headings and the four steps fade up every time they come into view
function initReveal() {
  if (!document.querySelector('.hero') || !('IntersectionObserver' in window)) return;

  const groups = document.querySelectorAll('main .section > .container');
  const items = [];

  groups.forEach((container) => {
    // eyebrow, title and sub-text come in one after the other
    const heading = container.querySelectorAll(':scope > .section__eyebrow, :scope > .section__title, :scope > .section__sub');
    heading.forEach((el, i) => { el.style.setProperty('--d', `${i * 80}ms`); items.push(el); });
  });
  document.querySelectorAll('.step').forEach((el, i) => {
    el.style.setProperty('--d', `${i * 120}ms`);
    items.push(el);
  });

  // Fade up when it comes into view, and reset when it leaves, so it plays again on the next scroll
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.intersectionRatio >= 0.15) {
        entry.target.classList.add('is-in');
      } else if (!entry.isIntersecting) {
        entry.target.classList.remove('is-in');
      }
    });
  }, { threshold: [0, 0.15], rootMargin: '0px 0px -8% 0px' });

  items.forEach((el) => {
    el.classList.add('reveal');
    observer.observe(el);
  });
}

// 7. ROAD: a dashed road links the four steps and a car drives along it as you scroll
function initRoad() {
  const steps = document.querySelector('.steps');
  if (!steps) return;

  const carIcon = '<svg viewBox="0 0 46 24" width="46" height="24" aria-hidden="true"><path d="M2 18v-4l6-1.5L14 6h16l7 6 7 1.5V18z" fill="currentColor"/><path d="M16 7.5h6V12H12z" fill="#fff" opacity=".85"/><circle cx="12" cy="18.5" r="4.2" fill="#0a0a0d" stroke="#fff" stroke-width="1.6"/><circle cx="35" cy="18.5" r="4.2" fill="#0a0a0d" stroke="#fff" stroke-width="1.6"/></svg>';

  // Wrap the list so the road can sit behind the numbered circles
  const wrap = document.createElement('div');
  wrap.className = 'steps-wrap';
  const road = document.createElement('div');
  road.className = 'road';
  road.setAttribute('aria-hidden', 'true');
  road.innerHTML = `<span class="road__track"></span><span class="road__fill"></span><span class="road__car">${carIcon}</span>`;
  steps.replaceWith(wrap);
  wrap.append(road, steps);
  steps.classList.add('road-on');

  const items = [...steps.querySelectorAll('.step')];
  const wide = window.matchMedia('(min-width: 901px)'); // the road is only drawn on wide screens
  let waiting = false;

  function update() {
    waiting = false;
    let progress = 1; // 0 = car at step 1, 1 = car at step 4
    if (!reduceMotion && wide.matches) {
      const top = steps.getBoundingClientRect().top;
      progress = clamp((window.innerHeight * 0.8 - top) / (window.innerHeight * 0.45), 0, 1);
    }
    wrap.style.setProperty('--p', progress.toFixed(3));
    // each circle turns red when the car reaches it
    items.forEach((item, i) => {
      item.classList.toggle('is-lit', progress >= i / (items.length - 1) - 0.001);
    });
  }

  function onScroll() {
    if (waiting) return;
    waiting = true;
    requestAnimationFrame(update);
  }

  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  update();
}

// 8. START: scroll effects work everywhere, cursor effects need a mouse, none run with "reduce motion"
initRoad();
if (!reduceMotion) initReveal();

if (hasMouse && !reduceMotion) {
  initHero();
  initCardTilt();
  initMagneticButtons();
}