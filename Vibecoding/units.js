/* =========================================================
   SugboDrive - units.js (for units.html)
   1. Mobile menu  2. Cars  3. Page elements  4. Show cards (search + sort)
   5. Compare bar  6. Compare window  7. Start
   ========================================================= */

// 1. MOBILE MENU: same as main.js
const menuButton = document.querySelector('.nav__toggle');
const menu = document.querySelector('#nav-menu');

menuButton.addEventListener('click', () => {
  const isOpen = menu.classList.toggle('is-open');
  menuButton.setAttribute('aria-expanded', String(isOpen));
});

// 2. CARS: edit this list to change what shows up. Add a photo by putting the
//    Add a photo by putting the file in the img folder and writing its path, e.g. photo: 'img/vios.png'
//    (check the seats, fuel and transmission, they are common specs, not your exact units)
const MAX_COMPARE = 2; // how many cars can be compared at once

const cars = [
  { name: 'Toyota Wigo',          type: 'Hatchback', seats: 5,  transmission: 'Automatic', fuel: 'Gasoline', bestFor: 'City driving',     photo: 'img/wigo.png', price: '[YOUR PRICE]' },
  { name: 'Toyota Vios',          type: 'Sedan',     seats: 5,  transmission: 'Automatic', fuel: 'Gasoline', bestFor: 'Small family trips', photo: 'img/vios.png', price: '[YOUR PRICE]' },
  { name: 'Toyota Avanza',        type: 'MPV',       seats: 7,  transmission: 'Automatic', fuel: 'Gasoline', bestFor: 'Family trips',     photo: 'img/avanza.png', price: '[YOUR PRICE]' },
  { name: 'Toyota Innova',        type: 'MPV',       seats: 7,  transmission: 'Automatic', fuel: 'Diesel',   bestFor: 'Family trips',     photo: 'img/innova.png', price: '[YOUR PRICE]' },
  { name: 'Toyota Rush',          type: 'SUV',       seats: 7,  transmission: 'Automatic', fuel: 'Gasoline', bestFor: 'Island adventure', photo: 'img/rush.png', price: '[YOUR PRICE]' },
  { name: 'Toyota Fortuner',      type: 'SUV',       seats: 7,  transmission: 'Automatic', fuel: 'Diesel',   bestFor: 'Island adventure', photo: 'img/fortuner.png', price: '[YOUR PRICE]' },
  { name: 'Toyota Hilux',         type: 'Pickup',    seats: 5,  transmission: 'Manual',    fuel: 'Diesel',   bestFor: 'Island adventure', photo: null, price: '[YOUR PRICE]' },
  { name: 'Toyota Hiace Commuter', type: 'Van',      seats: 15, transmission: 'Manual',    fuel: 'Diesel',   bestFor: 'Group getaways',   photo: null, price: '[YOUR PRICE]' }
];

// Search words for each car (so "van" finds the Hiace, but not the Avanza)
cars.forEach((car) => {
  car.words = [car.name, car.type, `${car.seats} seats`, car.transmission, car.fuel, car.bestFor]
    .join(' ')
    .toLowerCase()
    .split(/[^a-z0-9]+/)
    .filter(Boolean);
});

const checkIcon = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const closeIcon = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>';

// 3. PAGE ELEMENTS
const grid = document.querySelector('#units-grid');
const searchForm = document.querySelector('#search-form');
const searchInput = document.querySelector('#search-input');
const sortSelect = document.querySelector('#sort');
const resultCount = document.querySelector('#result-count');
const emptyMessage = document.querySelector('#empty');
const tripNote = document.querySelector('#trip-note');

const bar = document.querySelector('#compare-bar');
const barCount = document.querySelector('#compare-count');
const barMax = document.querySelector('#compare-max');
const barChips = document.querySelector('#compare-chips');
const clearButton = document.querySelector('#compare-clear');
const openButton = document.querySelector('#compare-open');

const modal = document.querySelector('#compare-modal');
const modalClose = document.querySelector('#modal-close');
const modalSub = document.querySelector('#compare-sub');
const modalCars = document.querySelector('#compare-cars');

// 4. SHOW CARDS: filter by the search words, then sort
function cardHtml(car) {
  // Show the photo if there is one, otherwise a labelled placeholder (also if the file name is wrong)
  const photo = car.photo
    ? `<img src="${car.photo}" alt="${car.name}" loading="lazy" onerror="console.warn('Photo not found:', this.src); this.outerHTML='<span>Photo: ${car.name}</span>'">`
    : `<span>Photo: ${car.name}</span>`;

  const tags = [`${car.seats} seats`, car.transmission, car.fuel]
    .map((tag) => `<li>${tag}</li>`)
    .join('');

  return `
    <article class="card">
      <div class="card__photo">
        <span class="card__badge card__badge--available">Available</span>
        <button class="compare-btn" type="button" data-car="${car.name}" aria-pressed="false" aria-label="Compare ${car.name}" title="Compare">⚖️</button>
        ${photo}
      </div>
      <div class="card__body">
        <p class="card__type">${car.type}</p>
        <h3 class="card__name">${car.name}</h3>
        <ul class="card__tags">${tags}</ul>
        <div class="card__footer">
          <span class="card__price">${car.price} / day</span>
          <button class="btn" type="button" data-unit="${car.name}">Reserve</button>
        </div>
      </div>
    </article>`;
}

function render() {
  const terms = searchInput.value.toLowerCase().split(/\s+/).filter(Boolean);
  const list = cars.filter((car) =>
    terms.every((term) => car.words.some((word) => word.startsWith(term)))
  );

  if (sortSelect.value === 'name') list.sort((a, b) => a.name.localeCompare(b.name));
  if (sortSelect.value === 'seats-low') list.sort((a, b) => a.seats - b.seats);
  if (sortSelect.value === 'seats-high') list.sort((a, b) => b.seats - a.seats);

  grid.innerHTML = list.map(cardHtml).join('');
  resultCount.innerHTML = `<strong>${list.length}</strong> ${list.length === 1 ? 'result' : 'results'}`;
  emptyMessage.hidden = list.length > 0;
  refreshCompareButtons();
}

searchInput.addEventListener('input', render);
sortSelect.addEventListener('change', render);
searchForm.addEventListener('submit', (event) => {
  event.preventDefault();
  render();
});

// 5. COMPARE BAR: the list of picked cars lives in compareList
let compareList = [];

grid.addEventListener('click', (event) => {
  const button = event.target.closest('.compare-btn');
  if (!button) return;

  const name = button.dataset.car;
  if (compareList.includes(name)) {
    compareList = compareList.filter((n) => n !== name);
  } else if (compareList.length < MAX_COMPARE) {
    compareList.push(name);
  }
  refreshCompare();
});

// Compare / Added look of every card button. When the list is full, the others are switched off.
function refreshCompareButtons() {
  grid.querySelectorAll('.compare-btn').forEach((button) => {
    const added = compareList.includes(button.dataset.car);
    button.classList.toggle('is-added', added);
    button.setAttribute('aria-pressed', String(added));
    button.disabled = !added && compareList.length >= MAX_COMPARE;
    button.innerHTML = added ? checkIcon : '⚖️'; // emoji when not picked, a check when added
    button.title = added ? 'Added, click to remove' : 'Compare';
  });
}

function updateBar() {
  bar.hidden = compareList.length === 0;
  barCount.textContent = compareList.length;
  barMax.textContent = `/${MAX_COMPARE}`;
  barChips.innerHTML = compareList.map((name) => `
    <li class="chip">
      <span>${name}</span>
      <button type="button" data-remove="${name}" aria-label="Remove ${name}">${closeIcon}</button>
    </li>`).join('');
  openButton.disabled = compareList.length < 2; // need at least 2 cars to compare
}

function refreshCompare() {
  refreshCompareButtons();
  updateBar();
}

barChips.addEventListener('click', (event) => {
  const button = event.target.closest('[data-remove]');
  if (!button) return;
  compareList = compareList.filter((n) => n !== button.dataset.remove);
  refreshCompare();
});

clearButton.addEventListener('click', () => {
  compareList = [];
  refreshCompare();
});

// 6. COMPARE WINDOW: opens with the picked cars side by side
let lastFocused = null;

function compareColumn(car) {
  // Show the photo if there is one, otherwise a labelled placeholder (also if the file name is wrong)
  const photo = car.photo
    ? `<img src="${car.photo}" alt="${car.name}" loading="lazy" onerror="console.warn('Photo not found:', this.src); this.outerHTML='<span>Photo: ${car.name}</span>'">`
    : `<span>Photo: ${car.name}</span>`;

  const rows = [
    ['Car type', car.type],
    ['Seats', car.seats],
    ['Transmission', car.transmission],
    ['Fuel', car.fuel],
    ['Best for', car.bestFor],
    ['Price per day', car.price]
  ].map(([label, value]) => `<div><dt>${label}</dt><dd>${value}</dd></div>`).join('');

  return `
    <article class="compare-car">
      <div class="card__photo">${photo}</div>
      <h3 class="compare-car__name">${car.name}</h3>
      <dl class="compare-car__rows">${rows}</dl>
      <button class="btn" type="button" data-contact>Reserve</button>
    </article>`;
}

function openModal() {
  const picked = compareList.map((name) => cars.find((car) => car.name === name));
  modalSub.textContent = `The ${picked.length} cars you picked, side by side.`;
  modalCars.style.setProperty('--cols', picked.length);
  modalCars.innerHTML = picked.map(compareColumn).join('');

  lastFocused = document.activeElement;
  modal.hidden = false;
  document.body.classList.add('no-scroll');
  modalClose.focus();
}

function closeModal() {
  modal.hidden = true;
  document.body.classList.remove('no-scroll');
  if (lastFocused) lastFocused.focus();
}

openButton.addEventListener('click', openModal);
modalClose.addEventListener('click', closeModal);
modal.addEventListener('click', (event) => {
  if (event.target === modal) closeModal(); // click on the dark area outside the window
});

document.addEventListener('keydown', (event) => {
  // while the contact window is open on top, it handles Escape and Tab itself
  const contactWindow = document.querySelector('#contact-modal');
  if (modal.hidden || (contactWindow && !contactWindow.hidden)) return;

  if (event.key === 'Escape') closeModal();

  // Keep Tab inside the window while it is open
  if (event.key === 'Tab') {
    const items = modal.querySelectorAll('a[href], button:not([disabled])');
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

// 7. START: read the link (?q=family or the booking bar on the home page), then show the cards
function formatDate(iso) {
  const [year, month, day] = iso.split('-').map(Number);
  const date = new Date(year, month - 1, day);
  if (Number.isNaN(date.getTime())) return iso;
  return date.toLocaleDateString('en-PH', { month: 'short', day: 'numeric', year: 'numeric' });
}

const params = new URLSearchParams(window.location.search);
searchInput.value = params.get('q') || params.get('type') || '';

const place = params.get('place');
const pickup = params.get('pickup');
const returnOn = params.get('return');
if (place && pickup && returnOn) {
  tripNote.textContent = `Your trip: ${place}, ${formatDate(pickup)} to ${formatDate(returnOn)}`;
  tripNote.hidden = false;
}

render();
updateBar();