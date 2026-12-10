document.addEventListener("submit", (event) => {
  const question = event.target.dataset.confirm;
  if (question && !window.confirm(question)) {
    event.preventDefault();
    return;
  }
  if (event.target.method.toLowerCase() === "post") {
    if (event.target.getAttribute("aria-busy") === "true") {
      event.preventDefault();
      return;
    }
    event.target.setAttribute("aria-busy", "true");
    const status = document.createElement("p");
    status.className = "helptext";
    status.setAttribute("role", "status");
    status.textContent = "İşlem sürüyor…";
    event.target.append(status);
  }
});

document.addEventListener("click", (event) => {
  const slot = event.target.closest("[data-booking-hour]");
  const hour = document.getElementById("id_hour");
  if (slot && hour) {
    const day = document.getElementById("id_day");
    if (day && slot.dataset.bookingDay) day.value = slot.dataset.bookingDay;
    hour.value = slot.dataset.bookingHour;
    hour.dispatchEvent(new Event("change", { bubbles: true }));
    hour.focus();
  }
});

const bookingForm = document.getElementById("booking-form");
if (bookingForm) {
  const kind = bookingForm.querySelector("#id_kind");
  const people = bookingForm.querySelector("#id_people");
  const day = bookingForm.querySelector("#id_day");
  const hour = bookingForm.querySelector("#id_hour");
  const duration = bookingForm.querySelector("#id_duration");
  const calendar = document.querySelector("#id_calendar-day");
  const refresh = () => {
    const team = kind.value === "team";
    people.disabled = !team;
    people.required = team;
    people.max = bookingForm.dataset.capacity;
    people.closest("p").hidden = !team;
    const start = Number(hour.value);
    const hours = Number(duration.value);
    const end = start + hours;
    const text = document.getElementById("booking-summary-text");
    text.textContent = `${day.value ? day.value.split("-").reverse().join(".") : "Tarih seçin"} · ${String(start).padStart(2, "0")}:00–${String(end).padStart(2, "0")}:00 · ${hours} saat · ${team ? `${people.value || "?"} kişilik ekip` : "Bireysel, 1 kişi"}`;
    if (calendar && day.value !== calendar.value) {
      text.textContent += " · Bu tarihin müsaitliğini saat tablosundan kontrol edin.";
    }
  };
  bookingForm.addEventListener("input", refresh);
  bookingForm.addEventListener("change", refresh);
  refresh();
}

const topic = document.getElementById("id_topic");
const counter = document.getElementById("topic-count");
if (topic && counter) {
  const refreshCount = () => { counter.textContent = `${topic.value.trim().length} / 200 karakter`; };
  topic.addEventListener("input", refreshCount);
  refreshCount();
}

// Zeynep 987ea96 mobile navigation; links remain visible when JavaScript is disabled.
const menuToggle = document.querySelector(".menu-toggle");
if (menuToggle) {
  menuToggle.parentElement.classList.add("nav-ready");
  menuToggle.addEventListener("click", () => {
    menuToggle.setAttribute("aria-expanded", String(menuToggle.getAttribute("aria-expanded") !== "true"));
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && menuToggle.getAttribute("aria-expanded") === "true") {
      menuToggle.setAttribute("aria-expanded", "false");
      menuToggle.focus();
    }
  });
}
