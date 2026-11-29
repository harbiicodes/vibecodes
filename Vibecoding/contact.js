/* =========================================================
   SugboDrive - contact.js (loaded on index.html and units.html)
   The headset button in the menu opens a small window with one tab per line.
   Each tab shows that line's number on a license plate, with a note that people can call or message it.
   Any button with  data-contact  opens the contact window (the headset button and the Reserve inside the unit window).
   Any button with  data-unit="Car name"  opens the unit window first (the Reserve buttons on the car cards),
   which shows that car's information and has its own Reserve button that opens the contact window.
   ========================================================= */

// YOUR PHONE NUMBERS GO HERE. Each line is one service and gets its own tab.
//   name   = the tab label
//   desc   = one short line under the tabs
//   number = the number shown on the plate (people can call or message it)
//   tip    = an extra sentence in the note about what to include when they reach out
// Add another { ... } line to add another service.
const contactLines = [
  { name: 'Inquiry', desc: 'Cars, rates or a new booking',         number: '+63 900 000 0001', tip: 'Tell us your dates and the car you like.' },
  { name: 'Concern', desc: 'A booking or rental you already have', number: '+63 900 000 0002', tip: 'Tell us your booking name and what you need help with.' }
];

(function () {
  const modal = document.querySelector('#contact-modal');
  if (!modal) return;

  const tabs = modal.querySelector('#contact-tabs');
  const panel = modal.querySelector('#contact-panel');
  const desc = modal.querySelector('#contact-desc');
  const numberEl = modal.querySelector('#contact-number');
  const tipEl = modal.querySelector('#contact-tip');
  const copyButton = modal.querySelector('#contact-copy');
  const copyLabel = modal.querySelector('#contact-copy-label');
  const closeButton = modal.querySelector('#contact-close');

  let current = 0;
  let lastFocused = null;
  let copyTimer = 0;

  // One tab per line
  function renderTabs() {
    tabs.innerHTML = contactLines.map((line, i) => `
      <button class="lane" type="button" role="tab" id="lane-${i}" aria-controls="contact-panel" data-lane="${i}">${line.name}</button>`).join('');
  }

  // Show the chosen line
  function select(index, moveFocus) {
    current = index;
    const line = contactLines[index];

    tabs.querySelectorAll('.lane').forEach((tab, i) => {
      const on = i === index;
      tab.setAttribute('aria-selected', String(on));
      tab.tabIndex = on ? 0 : -1;
      if (on && moveFocus) tab.focus();
    });
    panel.setAttribute('aria-labelledby', `lane-${index}`);

    desc.textContent = line.desc;
    numberEl.textContent = line.number;
    tipEl.textContent = line.tip || '';
    clearTimeout(copyTimer);
    copyLabel.textContent = 'Copy number';
  }

  function open() {
    lastFocused = document.activeElement;
    renderTabs();
    select(0, false);
    modal.hidden = false;
    document.body.classList.add('no-scroll');
    tabs.querySelector('.lane').focus();
  }

  function close() {
    modal.hidden = true;
    // keep the page locked if another window (like Compare cars) is still open underneath
    if (!document.querySelector('.modal:not([hidden])')) document.body.classList.remove('no-scroll');
    if (lastFocused) lastFocused.focus();
  }

  // Copy, with a fallback for pages that are not on https (like a file opened from your computer)
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text);
    return new Promise((resolve, reject) => {
      const box = document.createElement('textarea');
      box.value = text;
      box.setAttribute('readonly', '');
      box.style.position = 'fixed';
      box.style.opacity = '0';
      document.body.appendChild(box);
      box.select();
      const ok = document.execCommand('copy');
      box.remove();
      if (ok) resolve(); else reject();
    });
  }

  // Anything marked data-contact opens the window
  document.addEventListener('click', (event) => {
    if (event.target.closest('[data-contact]')) open();
  });

  tabs.addEventListener('click', (event) => {
    const tab = event.target.closest('[data-lane]');
    if (tab) select(Number(tab.dataset.lane), false);
  });

  copyButton.addEventListener('click', () => {
    copyText(contactLines[current].number)
      .then(() => { copyLabel.textContent = 'Copied!'; })
      .catch(() => { copyLabel.textContent = 'Press and hold the number'; });
    clearTimeout(copyTimer);
    copyTimer = setTimeout(() => { copyLabel.textContent = 'Copy number'; }, 2500);
  });

  // Closing: the X button, the dark area outside the window, or the Escape key
  closeButton.addEventListener('click', close);
  modal.addEventListener('click', (event) => {
    if (event.target === modal) close();
  });

  document.addEventListener('keydown', (event) => {
    if (modal.hidden) return;

    if (event.key === 'Escape') {
      close();
      event.stopImmediatePropagation(); // so the unit window underneath stays open
    }

    // Left and right arrows move between the tabs
    if ((event.key === 'ArrowRight' || event.key === 'ArrowLeft') && event.target.closest('[role="tab"]')) {
      event.preventDefault();
      const step = event.key === 'ArrowRight' ? 1 : contactLines.length - 1;
      select((current + step) % contactLines.length, true);
    }

    // Keep Tab inside the window while it is open
    if (event.key === 'Tab') {
      const items = [...modal.querySelectorAll('a[href], button')].filter((el) => el.offsetParent !== null);
      const first = items[0];
      const last = items[items.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    }
  });
  // ----- UNIT WINDOW: the car's information, shown before the contact window -----
  const unitModal = document.querySelector('#unit-modal');
  if (!unitModal) return;

  const unitPhoto = unitModal.querySelector('#unit-photo');
  const unitType = unitModal.querySelector('#unit-type');
  const unitName = unitModal.querySelector('#unit-name');
  const unitSpecs = unitModal.querySelector('#unit-specs');
  const unitPrice = unitModal.querySelector('#unit-price');
  const unitClose = unitModal.querySelector('#unit-close');
  let unitLastFocused = null;

  // The list of cars on this page: the full list on the units page, the most rented on the home page
  function findUnit(name) {
    const list = typeof cars !== 'undefined' ? cars : (typeof popularCars !== 'undefined' ? popularCars : []);
    return list.find((car) => car.name === name);
  }

  function openUnit(name) {
    const car = findUnit(name);
    if (!car) { open(); return; } // no information found, go straight to the contact window

    const badge = car.badge
      ? `<span class="card__badge">${car.badge}</span>`
      : '<span class="card__badge card__badge--available">Available</span>';
    const picture = car.photo
      ? `<img src="${car.photo}" alt="${car.name}" onerror="this.outerHTML='<span>Photo: ${car.name}</span>'">`
      : `<span>Photo: ${car.name}</span>`;
    unitPhoto.innerHTML = badge + picture;

    unitType.textContent = car.type || '';
    unitName.textContent = car.name;
    unitPrice.textContent = `${car.price} / day`;

    const rows = [
      ['Seats', car.seats ? `${car.seats} seats` : ''],
      ['Transmission', car.transmission],
      ['Fuel', car.fuel],
      ['Best for', car.bestFor]
    ].filter(([, value]) => value);
    unitSpecs.innerHTML = rows.map(([label, value]) => `<div><dt>${label}</dt><dd>${value}</dd></div>`).join('');

    unitLastFocused = document.activeElement;
    unitModal.hidden = false;
    document.body.classList.add('no-scroll');
    unitClose.focus();
  }

  function closeUnit() {
    unitModal.hidden = true;
    if (!document.querySelector('.modal:not([hidden])')) document.body.classList.remove('no-scroll');
    if (unitLastFocused) unitLastFocused.focus();
  }

  document.addEventListener('click', (event) => {
    const opener = event.target.closest('[data-unit]');
    if (opener) openUnit(opener.dataset.unit);
  });

  unitClose.addEventListener('click', closeUnit);
  unitModal.addEventListener('click', (event) => {
    if (event.target === unitModal) closeUnit();
  });

  document.addEventListener('keydown', (event) => {
    // while the contact window is open on top, it handles Escape and Tab itself
    if (unitModal.hidden || !modal.hidden) return;

    if (event.key === 'Escape') closeUnit();

    if (event.key === 'Tab') {
      const items = [...unitModal.querySelectorAll('a[href], button')].filter((el) => el.offsetParent !== null);
      const first = items[0];
      const last = items[items.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    }
  });
})();