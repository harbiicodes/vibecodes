/* =========================================================
   SugboDrive - main.js
   1. Mobile menu  2. Booking dates  3. Popular cars  4. Tourist spots
   ========================================================= */

// 1. MOBILE MENU: the "Menu" button shows/hides the links on small screens
const menuButton = document.querySelector('.nav__toggle');
const menu = document.querySelector('#nav-menu');

menuButton.addEventListener('click', () => {
  const isOpen = menu.classList.toggle('is-open');
  menuButton.setAttribute('aria-expanded', String(isOpen));
});

// 2. BOOKING DATES: no past dates, and return can't be before pick-up
const pickupDate = document.querySelector('#pickup-date');
const returnDate = document.querySelector('#return-date');

// Today's date in the visitor's own time zone, as YYYY-MM-DD
const offsetMs = new Date().getTimezoneOffset() * 60000;
const today = new Date(Date.now() - offsetMs).toISOString().slice(0, 10);

pickupDate.min = today;
returnDate.min = today;

pickupDate.addEventListener('change', () => {
  returnDate.min = pickupDate.value || today;
  if (returnDate.value && returnDate.value < returnDate.min) {
    returnDate.value = returnDate.min;
  }
});

// 3. POPULAR CARS: edit this list to change the cards. Add a photo by
//    The seats, fuel etc. show in the window that opens when Reserve is clicked.
//    Add a photo by putting the file in the img folder and writing its path, e.g. photo: 'img/vios.png'
const popularCars = [
  { name: 'Toyota Vios', type: 'Sedan', seats: 5, transmission: 'Automatic', fuel: 'Gasoline', bestFor: 'Small family trips',    badge: 'Most rented',    photo: 'img/vios.png', tags: ['5 seats', 'Automatic', 'Comfort sedan'], price: '[YOUR PRICE]' },
  { name: 'Toyota Innova', type: 'MPV', seats: 7, transmission: 'Automatic', fuel: 'Diesel', bestFor: 'Family trips',  badge: 'Family favorite', photo: 'img/innova.png', tags: ['7 seats', 'Diesel', 'Family trips'],    price: '[YOUR PRICE]' },
  { name: 'Toyota Fortuner', type: 'SUV', seats: 7, transmission: 'Automatic', fuel: 'Diesel', bestFor: 'Island adventure', badge: 'Adventure pick', photo: 'img/fortuner.png', tags: ['7 seats', '4x2 / 4x4', 'Adventure'],    price: '[YOUR PRICE]' }
];

const carGrid = document.querySelector('#popular-cars');

carGrid.innerHTML = popularCars.map((car) => {
  // Show the photo if there is one, otherwise a labelled placeholder (also if the file name is wrong)
  const photo = car.photo
    ? `<img src="${car.photo}" alt="${car.name}" loading="lazy" onerror="console.warn('Photo not found:', this.src); this.outerHTML='<span>Photo: ${car.name}</span>'">`
    : `<span>Photo: ${car.name}</span>`;

  const tags = car.tags.map((tag) => `<li>${tag}</li>`).join('');

  return `
    <article class="card">
      <div class="card__photo">
        <span class="card__badge">${car.badge}</span>
        ${photo}
      </div>
      <div class="card__body">
        <h3 class="card__name">${car.name}</h3>
        <ul class="card__tags">${tags}</ul>
        <div class="card__footer">
          <span class="card__price">${car.price} / day</span>
          <button class="btn" type="button" data-unit="${car.name}">Reserve</button>
        </div>
      </div>
    </article>`;
}).join('');


// 4. TOURIST SPOTS: edit this list to change the cards in "Where will you go?"
//    Add a photo of the place by putting the file in the img folder and writing its path,
//    e.g. photo: 'img/kawasan.jpg'. Use your own photos or ones you have the right to use.
//    drive = rough travel time, please check and adjust it to match your own experience
//    rideImg = the picture of the suggested Toyota (null shows no picture)
//    search = the word the Rent button searches for on the units page
const spots = [
  {
    name: 'Kawasan Falls', area: 'Badian, South Cebu', photo: null,
    pitch: 'Turquoise waterfalls and the starting point for canyoneering in Cebu.',
    drive: 'About 3 hours from Cebu City',
    ride: 'Toyota Fortuner', rideImg: 'img/fortuner.png', search: 'fortuner',
    why: 'A big, comfortable cabin for the long road south, with room for dry bags and canyoneering gear.'
  },
  {
    name: 'Moalboal', area: 'Panagsama, South Cebu', photo: null,
    pitch: 'Snorkel beside the sardine run just a few steps from the beach.',
    drive: 'About 3 hours from Cebu City',
    ride: 'Toyota Innova', rideImg: 'img/innova.png', search: 'innova',
    why: 'Seven seats for the whole family and a diesel engine that keeps the long south drive light on fuel.'
  },
  {
    name: 'Temple of Leah & Sirao', area: 'Busay, Cebu City', photo: null,
    pitch: 'A Roman-style temple and a flower garden in the cool hills above the city.',
    drive: 'About 1 hour from downtown',
    ride: 'Toyota Vios', rideImg: 'img/vios.png', search: 'vios',
    why: 'A smooth, comfortable sedan for the hillside road up to Busay, and easy to park at the viewpoints.'
  }
];

const spotGrid = document.querySelector('#spot-grid');

function spotHtml(spot) {
  // Show the photo if there is one, otherwise a labelled placeholder (also if the file name is wrong)
  const photo = spot.photo
    ? `<img src="${spot.photo}" alt="${spot.name}" loading="lazy" onerror="console.warn('Photo not found:', this.src); this.outerHTML='<span class=&quot;spot__ph&quot;>Photo: ${spot.name}</span>'">`
    : `<span class="spot__ph">Photo: ${spot.name}</span>`;

  // The picture of the Toyota is left out if there is no file for it
  const rideImg = spot.rideImg
    ? `<img class="ride__img" src="${spot.rideImg}" alt="" onerror="this.remove()">`
    : '';

  return `
    <article class="spot">
      <div class="spot__photo">
        ${photo}
        <span class="spot__area">${spot.area}</span>
        <h3 class="spot__name">${spot.name}</h3>
      </div>
      <div class="spot__body">
        <p class="spot__pitch">${spot.pitch}</p>
        <p class="spot__drive">${spot.drive}</p>
        <div class="ride">
          ${rideImg}
          <div>
            <p class="ride__label">Best ride</p>
            <p class="ride__name">${spot.ride}</p>
          </div>
        </div>
        <p class="ride__why">${spot.why}</p>
        <a class="btn" href="units.html?q=${spot.search}">Rent the ${spot.ride.replace('Toyota ', '')}</a>
      </div>
    </article>`;
}

spotGrid.innerHTML = spots.map(spotHtml).join('');