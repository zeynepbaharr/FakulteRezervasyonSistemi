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
    const slotNodes=[...document.querySelectorAll('[data-slot-hour]')];
    const openHours=new Set([...document.querySelectorAll('[data-booking-hour]')].map(e=>Number(e.dataset.bookingHour)));
    const sameDay=calendar && day.value===calendar.value;
    const usable=h=>Number.isInteger(hours) && hours>=1 && hours<=3 && h+hours<=22 && (!sameDay || Array.from({length:hours},(_,i)=>h+i).every(x=>openHours.has(x)));
    for(const option of hour.options) option.disabled=!usable(Number(option.value));
    duration.setCustomValidity(usable(start)?'':'Seçilen aralık uygun değil. Müsait ve ardışık 1–3 saat seçin.');
    for(const node of slotNodes) node.classList.toggle('selected-slot',node.classList.contains('slot-open') && sameDay && Number(node.dataset.slotHour)>=start && Number(node.dataset.slotHour)<end);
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

const verificationToken = document.querySelector('#verification-token');
if (verificationToken && location.hash) { verificationToken.value = location.hash.slice(1); history.replaceState(null, '', location.pathname); }

for (const input of document.querySelectorAll('input[type="password"]')) {
 const button=document.createElement('button'); button.type='button'; button.className='password-toggle'; button.textContent='Şifreyi göster'; button.setAttribute('aria-controls',input.id); button.setAttribute('aria-pressed','false');
 input.after(button);
 button.addEventListener('click',()=>{ const show=input.type==='password'; input.type=show?'text':'password'; button.textContent=show?'Şifreyi gizle':'Şifreyi göster'; button.setAttribute('aria-pressed',String(show)); });
 const help=document.createElement('small'); help.setAttribute('aria-live','polite'); button.after(help);
 input.addEventListener('keyup',e=>{ help.textContent=e.getModifierState('CapsLock')?'Caps Lock açık.':''; });
 if(input.autocomplete==='new-password' || /new_password|^id_password$/.test(input.id) && document.querySelector('#id_first_name')) {
  input.addEventListener('input',()=>{ const p=input.value; help.textContent=`${p.length}/20 karakter · ${p.length>=8 && p.length<=20?'✓':'○'} 8–20 karakter · ${/\p{L}/u.test(p)?'✓':'○'} Harf · ${/\p{N}/u.test(p)?'✓':'○'} Rakam`; });
 }
}

const officeStart=document.querySelector('#id_start'), officeEnd=document.querySelector('#id_end');
if(officeStart && officeEnd){
 const preview=document.createElement('p'); preview.setAttribute('aria-live','polite'); officeEnd.closest('p').after(preview);
 const update=()=>{const minutes=v=>Number(v.slice(0,2))*60+Number(v.slice(3)); const a=minutes(officeStart.value),b=minutes(officeEnd.value); preview.textContent=a>=480&&b<=1080&&b>a&&b-a<=240&&(b-a)%20===0?`${(b-a)/20} adet 20 dakikalık görüşme dilimi açılacak.`:'08:00–18:00 arasında, 20 dakikanın katı ve en fazla 4 saat seçin.';};
 officeStart.addEventListener('input',update);officeEnd.addEventListener('input',update);update();
}
window.addEventListener('pageshow',()=>{for(const f of document.querySelectorAll('form[aria-busy]'))f.removeAttribute('aria-busy');});

const resendButton=document.querySelector('[data-resend-wait]');
if(resendButton){let seconds=Number(resendButton.dataset.resendWait)||0;const label=document.querySelector('#resend-countdown');const tick=()=>{resendButton.disabled=seconds>0;label.textContent=seconds>0?` ${seconds} saniye sonra tekrar gönderebilirsiniz.`:'';seconds=Math.max(0,seconds-1);};tick();const timer=setInterval(()=>{if(seconds===0){tick();clearInterval(timer);}else tick();},1000);}
