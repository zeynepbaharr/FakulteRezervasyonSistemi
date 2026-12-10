document.addEventListener("submit", (event) => {
  const question = event.target.dataset.confirm;
  if (question && !window.confirm(question)) {
    event.preventDefault();
  }
});

document.addEventListener("click", (event) => {
  const slot = event.target.closest("[data-booking-hour]");
  const hour = document.getElementById("id_hour");
  const day = document.getElementById("id_day");
  if (slot && hour && day) {
    day.value = slot.dataset.bookingDay;
    hour.value = slot.dataset.bookingHour;
    hour.focus();
  }
});

const menuToggle = document.querySelector(".menu-toggle");
if (menuToggle) {
  menuToggle.parentElement.classList.add("nav-ready");
  menuToggle.addEventListener("click", () => {
    const expanded = menuToggle.getAttribute("aria-expanded") === "true";
    menuToggle.setAttribute("aria-expanded", String(!expanded));
  });
}
