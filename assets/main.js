// Home: the phone beside the five screens shows the one being read — the last step whose top has passed the
// middle of the window — or the one whose title was clicked. The step lights up in its colour, the halo behind
// the phone takes it too, and a row of dots under the phone shows where you are and jumps to a screen.
(() => {
  const preview = document.querySelector(".preview");
  const steps = [...document.querySelectorAll(".step[data-screen]")];
  const shots = [...document.querySelectorAll(".preview img[data-screen]")];
  if (!preview || !steps.length || !shots.length) return;

  const dots = document.createElement("nav");
  dots.className = "dots";
  dots.setAttribute("aria-label", preview.dataset.dots || "Screens");
  const buttons = steps.map((step) => {
    const button = document.createElement("button");
    button.type = "button";
    button.style.setProperty("--c", step.style.getPropertyValue("--c"));
    button.setAttribute("aria-label", step.querySelector("h3").textContent);
    button.addEventListener("click", () => show(step.dataset.screen, true));
    dots.append(button);
    return button;
  });
  preview.append(dots);

  let current = null;
  // A click holds its screen until the reader scrolls on, so the step it picked isn't replaced at once.
  let held = false;
  let lastY = scrollY;
  const show = (name, hold = false) => {
    held = hold;
    if (hold) lastY = scrollY;
    if (name === current) return;
    current = name;
    steps.forEach((step, i) => {
      const on = step.dataset.screen === name;
      step.classList.toggle("is-active", on);
      buttons[i].setAttribute("aria-current", String(on));
      if (on) preview.style.setProperty("--halo", step.dataset.halo);
    });
    shots.forEach((img) => img.classList.toggle("is-active", img.dataset.screen === name));
  };

  steps.forEach((step) => step.querySelector("button").addEventListener("click", () => show(step.dataset.screen, true)));

  const fromScroll = () => {
    const middle = innerHeight / 2;
    let name = steps[0].dataset.screen;
    for (const step of steps) if (step.getBoundingClientRect().top <= middle) name = step.dataset.screen;
    show(name);
  };

  let queued = false;
  addEventListener("scroll", () => {
    if (held && Math.abs(scrollY - lastY) < 80) return;
    lastY = scrollY;
    if (queued) return;
    queued = true;
    requestAnimationFrame(() => { queued = false; fromScroll(); });
  }, { passive: true });
  addEventListener("resize", fromScroll);
  fromScroll();
})();
