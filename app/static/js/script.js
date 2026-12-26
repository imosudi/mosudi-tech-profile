document.addEventListener("DOMContentLoaded", function () {
  // Back-to-top button
  const backToTop = document.getElementById("backToTop");
  if (backToTop) {
    window.addEventListener("scroll", function () {
      backToTop.style.display = window.scrollY > 300 ? "block" : "none";
    }, { passive: true });
    backToTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  // Initialise AOS animations when loaded
  if (typeof window.AOS !== "undefined") {
    const prefersReduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    window.AOS.init({ duration: 700, once: true, disable: prefersReduced });
  }

  // Typed.js only on pages containing #typed-text
  const typedTarget = document.getElementById("typed-text");
  if (typedTarget && typeof window.Typed !== "undefined") {
    new window.Typed("#typed-text", {
      strings: [
        "Network Infrastructure",
        "Full-Stack Software Developer",
        "IoT Specialist",
        "Edge Systems Researcher",
        "Tech Support Specialist",
      ],
      typeSpeed: 60,
      backSpeed: 35,
      backDelay: 1500,
      loop: true,
    });
  }

  // VanillaTilt only where [data-tilt] is explicitly used and motion is allowed
  const tiltNodes = document.querySelectorAll("[data-tilt]");
  const reducedMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (tiltNodes.length > 0 && !reducedMotion && typeof window.VanillaTilt !== "undefined") {
    window.VanillaTilt.init(tiltNodes, {
      max: 8,
      speed: 400,
      glare: true,
      "max-glare": 0.15,
    });
  }
});

function showToast(message, type = "success") {
  if (typeof window.Toastify === "undefined") {
    return;
  }
  window.Toastify({
    text: message,
    duration: 3000,
    gravity: "top",
    position: "right",
    backgroundColor: type === "success" ? "#198754" : "#dc3545",
  }).showToast();
}
