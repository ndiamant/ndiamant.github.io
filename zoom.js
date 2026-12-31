document.getElementById("website").addEventListener("click", event => {
  if (event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey ||
      matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  event.preventDefault();

  const link = event.currentTarget.getBoundingClientRect();
  const origin = `${link.left + link.width / 2}px ${link.top + link.height / 2}px`;
  const overlay = document.createElement("div");
  overlay.setAttribute("aria-hidden", "true");
  overlay.style.cssText = "position:fixed;inset:0;overflow:hidden;z-index:1000;background:white";
  const page = document.getElementById("page-wrap");

  // Match the live viewport, including its scroll position and current canvas frame.
  function snapshot() {
    const layer = document.createElement("div");
    layer.style.cssText = "position:absolute;inset:0;overflow:hidden;background:white";
    layer.inert = true;
    layer.style.transformOrigin = origin;
    const copy = page.cloneNode(true);
    copy.style.position = "relative";
    copy.style.top = -scrollY + "px";
    copy.querySelector("canvas").getContext("2d").drawImage(page.querySelector("canvas"), 0, 0);
    layer.append(copy);
    overlay.append(layer);
    return layer;
  }

  const outer = snapshot();
  const inner = snapshot();
  inner.style.boxShadow = "0 0 0 2px #0003, 0 8px 60px #0003";
  document.body.append(overlay);

  // Scaling both views around the same point lands the miniature exactly on the original.
  const options = { duration: 1750, easing: "cubic-bezier(.5,0,.3,1)", fill: "both" };
  const scales = Array.from({ length: 25 }, (_, i) => 12 ** (i / 24));
  const frames = divisor => scales.map(s => ({ transform: `scale(${s / divisor})` }));
  const zoom = outer.animate(frames(1), options);
  inner.animate(frames(12), options);
  inner.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 180, fill: "both" });

  const listeners = new AbortController();
  function finish() {
    listeners.abort();
    overlay.remove();
  }
  zoom.onfinish = finish;
  const on = (name, fn) => window.addEventListener(name, fn, { signal: listeners.signal });
  on("keydown", e => { if (e.key === "Escape" || e.key === "Tab") finish(); });
  on("resize", finish);
  on("scroll", finish);
  on("beforeprint", finish);
});
