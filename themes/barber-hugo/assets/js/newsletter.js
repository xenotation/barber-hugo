(() => {
  const dialog = document.querySelector("#newsletter");
  if (!dialog || typeof dialog.showModal !== "function") return;

  const key = "barber-newsletter-seen";
  function seenInSession() {
    try {
      return sessionStorage.getItem(key) === "1";
    } catch {
      return false;
    }
  }

  let hasSeen = seenInSession();
  const signup = dialog.querySelector('form[name="newsletter"]');
  if (signup) signup.addEventListener("submit", async event => {
    event.preventDefault();
    const button = signup.querySelector("button");
    const status = signup.querySelector('[role="status"]');
    if (button.disabled) return;
    button.disabled = true;
    status.textContent = "Изпращане…";
    try {
      const response = await fetch(signup.action, {
        method: "POST",
        headers: {"Content-Type": "application/x-www-form-urlencoded"},
        body: new URLSearchParams(new FormData(signup))
      });
      if (!response.ok) throw new Error();
      signup.reset();
      signup.querySelector(".subscribe-fields").hidden = true;
      signup.querySelector("label[for]").hidden = true;
      status.textContent = "Благодаря! Заявката за абонамент е получена.";
    } catch {
      status.textContent = "Заявката не беше изпратена. Опитай отново или пиши на посочения адрес.";
      button.disabled = false;
    }
  });

  let remaining = 5 * 60 * 1000;
  let started = null;
  let timer;
  let previousFocus;

  function pause() {
    clearTimeout(timer);
    if (started !== null) {
      remaining -= performance.now() - started;
      started = null;
    }
  }

  function open() {
    if (dialog.open) return;
    previousFocus = document.activeElement;
    dialog.showModal();
    pause();
    hasSeen = true;
    try {
      sessionStorage.setItem(key, "1");
    } catch {
      // No persistent state is needed for the form.
    }
  }

  function resume() {
    if (hasSeen || started !== null || document.visibilityState !== "visible") return;
    started = performance.now();
    timer = setTimeout(() => {
      pause();
      if (document.visibilityState !== "visible") return;
      if (remaining <= 0) open();
      else resume();
    }, Math.max(0, remaining));
  }

  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "visible") resume();
    else pause();
  });
  window.addEventListener("pagehide", pause);
  window.addEventListener("pageshow", () => {
    hasSeen ||= seenInSession();
    if (hasSeen) pause();
    else resume();
  });

  for (const button of document.querySelectorAll("[data-newsletter-open]")) {
    button.hidden = false;
    button.addEventListener("click", open);
  }

  dialog.addEventListener("close", () => {
    if (previousFocus instanceof HTMLElement) previousFocus.focus({ preventScroll: true });
  });

  resume();
})();
