const dialog = document.querySelector("#signup");
const button = document.querySelector("[data-signup]");
const key = "signup-seen";
let remaining = Number(dialog.dataset.minutes) * 60000;
let start;
let timer;

function pause() {
  clearTimeout(timer);
  if (start !== undefined) remaining -= performance.now() - start;
  start = undefined;
}

function openSignup() {
  pause();
  dialog.showModal();
  try { sessionStorage.setItem(key, "yes"); } catch {}
}

function resume() {
  if (document.hidden || dialog.open || start !== undefined) return;
  try { if (sessionStorage.getItem(key)) return; } catch {}
  start = performance.now();
  timer = setTimeout(openSignup, remaining);
}

button.addEventListener("click", openSignup);
document.addEventListener("visibilitychange", () => document.hidden ? pause() : resume());
window.addEventListener("pagehide", pause);
window.addEventListener("pageshow", resume);
resume();
