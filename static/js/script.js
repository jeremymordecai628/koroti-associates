document.addEventListener("DOMContentLoaded", () => {

  const navLinks = document.querySelectorAll("nav a");
  const sections = document.querySelectorAll("section");

  // Hide all sections except home
  sections.forEach(sec => {
    if (!sec.classList.contains("active")) {
      sec.style.display = "none";
    }
  });

  navLinks.forEach(link => {
    link.addEventListener("click", event => {
      event.preventDefault();

      const target = link.getAttribute("data-target");

      // Update active nav link
      navLinks.forEach(l => l.classList.remove("active"));
      link.classList.add("active");

      // Switch visible sections
      sections.forEach(sec => {
        if (sec.id === target) {
          sec.style.display = "block";
          sec.classList.add("active");
        } else {
          sec.style.display = "none";
          sec.classList.remove("active");
        }
      });

    });
  });

});

