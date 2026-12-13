// Keep the reading order. Give each card enough 4px rows for its content.
const observer = new ResizeObserver(entries => {
  for (const { target } of entries) {
    const rows = Math.ceil(target.offsetHeight / 4);
    target.parentElement.style.setProperty("--rows", rows);
  }
});

for (const card of document.querySelectorAll(".post-card-link")) observer.observe(card);
document.querySelector(".post-list")?.classList.add("masonry");
