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
//    putting the file in img/cars/ and writing its path, e.g. 'img/cars/vios.jpg'
const popularCars = [
  { name: 'Toyota Vios',    badge: 'Most rented',    photo: 'img/vios.png', tags: ['5 seats', 'Automatic', 'Comfort sedan'], price: '₱1,800' },
  { name: 'Toyota Innova',  badge: 'Family favorite', photo: 'img/innova.png', tags: ['7 seats', 'Diesel', 'Family trips'],    price: '₱3,000' },
  { name: 'Toyota Fortuner', badge: 'Adventure pick', photo: 'img/fortuner.png', tags: ['7 seats', '4x2 / 4x4', 'Adventure'],    price: '₱3,800' }
];

const carGrid = document.querySelector('#popular-cars');

carGrid.innerHTML = popularCars.map((car) => {
  // Show the photo if there is one, otherwise a labelled placeholder
  const photo = car.photo
    ? `<img src="${car.photo}" alt="${car.name}">`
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
          <a class="btn" href="units.html">Reserve</a>
        </div>
      </div>
    </article>`;
}).join('');