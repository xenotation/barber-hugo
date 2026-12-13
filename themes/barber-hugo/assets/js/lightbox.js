const viewer = document.querySelector("#viewer");
const photos = [...document.querySelectorAll(".post img:not(a img, .initial-image)")];
const stage = viewer.querySelector(".stage");
const image = new Image();
stage.append(image);
const tiles = viewer.querySelector(".tiles");
const caption = viewer.querySelector("#photo-caption");
const counter = viewer.querySelector(".counter");
let current = 0;
let scale = 1;
let deepZoom;
let library;

// The tile viewer is only needed for a photograph with a Deep Zoom descriptor.
function loadTiles(url) {
  library ??= new Promise((resolve, reject) => {
    const script = document.createElement("script");
    script.src = "https://cdn.jsdelivr.net/npm/openseadragon@6.1.1/build/openseadragon/openseadragon.min.js";
    script.integrity = "sha384-KKly+4vqqBHitr2XfNKWa3+0asIVpzYs2HijkM/zz0X6rgnyLuQEVERX9HqkM5/P";
    script.crossOrigin = "anonymous";
    script.onload = resolve;
    script.onerror = reject;
    document.head.append(script);
  });

  library.then(() => {
    if (!viewer.open || photos[current].dataset.dzi !== url || deepZoom) return;
    tiles.hidden = false;
    deepZoom = OpenSeadragon({
      element: tiles, tileSources: url, showNavigationControl: false,
      drawer: "canvas", animationTime: .25, maxZoomPixelRatio: 2,
      gestureSettingsMouse: { clickToZoom: true }
    });
    deepZoom.addHandler("open", () => { stage.hidden = true; });
    deepZoom.addHandler("open-failed", closeTiles);
  }).catch(closeTiles);
}

function closeTiles() {
  deepZoom?.destroy();
  deepZoom = null;
  tiles.hidden = true;
  stage.hidden = false;
}

function zoom(factor) {
  if (deepZoom?.isOpen()) {
    if (factor) deepZoom.viewport.zoomBy(factor);
    else deepZoom.viewport.goHome();
    deepZoom.viewport.applyConstraints();
    return;
  }
  const width = stage.clientWidth;
  const height = stage.clientHeight;
  const x = (stage.scrollLeft + width / 2) / stage.scrollWidth;
  const y = (stage.scrollTop + height / 2) / stage.scrollHeight;
  scale = factor ? Math.min(8, Math.max(1, scale * factor)) : 1;
  stage.classList.toggle("zoomed", scale > 1);
  image.style.width = image.style.height = "100%";
  if (scale === 1 || !image.naturalWidth) return;
  const ratio = image.naturalWidth / image.naturalHeight;
  image.style.width = Math.min(width, height * ratio) * scale + "px";
  image.style.height = Math.min(height, width / ratio) * scale + "px";
  stage.scrollLeft = x * stage.scrollWidth - width / 2;
  stage.scrollTop = y * stage.scrollHeight - height / 2;
}

function show(index) {
  closeTiles();
  current = (index + photos.length) % photos.length;
  const photo = photos[current];
  const label = photo.closest("figure")?.querySelector("figcaption")
    || photo.closest("table")?.querySelector("tbody td:only-child");
  caption.textContent = label?.textContent.trim() || photo.alt;
  caption.scrollTop = 0;
  counter.textContent = (current + 1) + " / " + photos.length;
  image.src = photo.src;
  image.alt = photo.alt;
  if (!viewer.open) viewer.showModal();
  zoom(0);
  if (photo.dataset.dzi) loadTiles(photo.dataset.dzi);
}

photos.forEach((photo, index) => {
  photo.tabIndex = 0;
  photo.setAttribute("role", "button");
  photo.setAttribute("aria-label", "Увеличи · " + photo.alt);
  photo.onclick = () => show(index);
  photo.onkeydown = event => {
    if (event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      show(index);
    }
  };
});

for (const button of viewer.querySelectorAll(".previous, .next")) {
  button.hidden = photos.length < 2;
  button.onclick = () => show(current + (button.matches(".next") ? 1 : -1));
}
viewer.querySelector(".close").onclick = () => viewer.close();
viewer.querySelector(".zoom-in").onclick = () => zoom(1.6);
viewer.querySelector(".zoom-out").onclick = () => zoom(1 / 1.6);
viewer.querySelector(".reset").onclick = () => zoom(0);
viewer.onclose = () => {
  closeTiles();
  image.removeAttribute("src");
};
viewer.onkeydown = event => {
  const keys = {
    ArrowLeft: () => show(current - 1), ArrowRight: () => show(current + 1),
    "+": () => zoom(1.6), "=": () => zoom(1.6),
    "-": () => zoom(1 / 1.6), "0": () => zoom(0)
  };
  if (Object.hasOwn(keys, event.key) && !event.ctrlKey && !event.metaKey) {
    event.preventDefault();
    keys[event.key]();
  }
};

stage.onwheel = event => {
  if (event.ctrlKey) return;
  event.preventDefault();
  zoom(event.deltaY < 0 ? 1.15 : 1 / 1.15);
};
image.draggable = false;
stage.onpointerdown = event => {
  if (!event.isPrimary || event.button !== 0) return;
  const startX = event.clientX, startY = event.clientY;
  const left = stage.scrollLeft, top = stage.scrollTop;
  stage.setPointerCapture(event.pointerId);
  stage.onpointermove = move => {
    if (scale > 1 && move.pointerType === "mouse") {
      stage.scrollLeft = left + startX - move.clientX;
      stage.scrollTop = top + startY - move.clientY;
    }
  };
  stage.onpointerup = end => {
    const dx = end.clientX - startX, dy = end.clientY - startY;
    if (scale === 1 && Math.abs(dx) > Math.max(50, Math.abs(dy))) show(current - Math.sign(dx));
    else if (Math.hypot(dx, dy) < 6) zoom(scale > 1 ? 0 : 2);
  };
  stage.onlostpointercapture = () => {
    stage.onpointermove = stage.onpointerup = null;
  };
};
