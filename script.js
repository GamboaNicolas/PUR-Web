const menuButton = document.querySelector(".menu-button");
const nav = document.querySelector("#main-nav");
const form = document.querySelector("#demo-form");
const formStatus = document.querySelector("#form-status");
const year = document.querySelector("#year");

if (year) {
  year.textContent = new Date().getFullYear();
}

if (menuButton && nav) {
  menuButton.addEventListener("click", () => {
    const isOpen = nav.classList.toggle("is-open");
    menuButton.setAttribute("aria-expanded", String(isOpen));
  });

  nav.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      nav.classList.remove("is-open");
      menuButton.setAttribute("aria-expanded", "false");
    });
  });
}

if (form && formStatus) {
  form.addEventListener("submit", (event) => {
    event.preventDefault();

    const data = new FormData(form);
    const name = String(data.get("name") || "").trim();

    formStatus.textContent = name
      ? `Gracias, ${name}. El envío fue simulado correctamente.`
      : "El envío fue simulado correctamente.";

    form.reset();
  });
}
