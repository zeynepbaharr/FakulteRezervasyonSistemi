document.addEventListener("submit", (event) => {
  const question = event.target.dataset.confirm;
  if (question && !window.confirm(question)) {
    event.preventDefault();
  }
});

document.addEventListener("click", (event) => {
  const slot = event.target.closest("[data-booking-hour]");
  const hour = document.getElementById("id_hour");
  if (slot && hour) {
    hour.value = slot.dataset.bookingHour;
    hour.focus();
  }
});
