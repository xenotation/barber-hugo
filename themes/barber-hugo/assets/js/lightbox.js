const photos = document.querySelectorAll(".post img:not(a img, .initial-image)");
const zoom = mediumZoom(photos, { background: "#08090df5", margin: 18 });

for (const photo of photos) {
  photo.tabIndex = 0;
  photo.setAttribute("role", "button");
  photo.setAttribute("aria-label", "Увеличи · " + photo.alt);
  photo.dataset.zoomSrc = photo.src;
  photo.addEventListener("keydown", event => {
    if (event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      zoom.toggle({ target: photo });
    }
  });
}
