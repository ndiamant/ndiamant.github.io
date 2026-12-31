const canvas = document.getElementById("pic");
const ctx = canvas.getContext("2d");
const full = canvas.hasAttribute("data-full");
const count = full ? 500 : 20;
const size = full ? 15 : 9;

if (full) {
  canvas.width = innerWidth - 40;
  canvas.height = innerHeight - 40;
} else if (innerWidth <= 840) {
  const contact = document.querySelector("#contact-info p");
  contact.before(canvas.parentElement);
  canvas.width = 120;
  canvas.height = contact.offsetHeight;
} else {
  const intro = document.getElementById("objective");
  canvas.width = document.getElementById("page-wrap").offsetWidth - intro.offsetWidth - 16;
  canvas.height = intro.offsetHeight;
}

// Keep the walk in CSS pixels and draw the small header at display resolution.
const { width, height } = canvas;
const scale = full ? 1 : window.devicePixelRatio || 1;
canvas.style.width = width + "px";
canvas.style.height = height + "px";
canvas.width = Math.round(width * scale);
canvas.height = Math.round(height * scale);
const pixelSize = Math.round(size * scale);

const palettes = [
  t => `rgb(${50 + 100*t}, ${50 + 150*t}, ${200 + 50*t})`,
  () => "rgba(0,0,0,.3)",
  t => `rgb(${200 + 50*t}, ${50 + 50*t}, 0)`,
  t => `rgb(${200 + 50*t}, ${10 + 100*t}, ${50 + 150*t})`,
  t => `rgb(${50 + 100*t}, ${200 + 50*t}, ${50 + 50*t})`,
];
const palette = palettes[Math.floor(Math.random() * palettes.length)];
for (const heading of document.querySelectorAll("h2.section")) {
  heading.style.color = palette === palettes[1] ? "black" : palette(0.4);
}

// The squares share one walk, so consecutive destinations stay one step apart.
const position = { x: 20, y: 20 };
const squares = Array.from({ length: count }, (_, i) => ({
  x: 20, y: 20, from: 20, to: 20, step: -1, delay: i, color: palette(i / count),
}));

function draw(time) {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  for (const square of squares) {
    const elapsed = Math.max(0, time - square.delay) / 1000;
    const step = Math.floor(elapsed);
    const axis = step % 2 ? "x" : "y";
    if (step !== square.step && time >= square.delay) {
      square[axis === "x" ? "y" : "x"] = square.to;
      const limit = axis === "x" ? width : height;
      const pos = position[axis];
      const forward = pos <= 2 * size || (pos < limit - 2 * size && Math.random() > 0.5);
      position[axis] += forward ? size : -size;
      square.step = step;
      square.from = square[axis];
      square.to = position[axis];
    }
    const t = elapsed - step;
    const ease = t < 0.5 ? 4*t*t*t : 1 - 4*(1-t)**3;
    square[axis] = square.from + (square.to - square.from) * ease;
    ctx.fillStyle = square.color;
    const x = square.x * scale;
    const y = square.y * scale;
    ctx.fillRect(full ? x : Math.round(x), full ? y : Math.round(y), pixelSize, pixelSize);
  }
}

let visible = false;
let frameId = null;
let time = 0;
let last = null;

function tick(now) {
  if (last !== null) time += Math.min(now - last, 100);
  last = now;
  draw(time);
  frameId = requestAnimationFrame(tick);
}

function updatePlayback() {
  if (visible && !document.hidden) {
    if (frameId === null) frameId = requestAnimationFrame(tick);
  } else {
    cancelAnimationFrame(frameId);
    frameId = null;
    last = null;
  }
}

draw(0);
document.addEventListener("visibilitychange", updatePlayback);
new IntersectionObserver(([entry]) => {
  visible = entry.isIntersecting;
  updatePlayback();
}).observe(canvas);
