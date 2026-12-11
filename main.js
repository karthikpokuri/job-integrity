document.addEventListener("DOMContentLoaded", function () {
  const mobileMenuBtn = document.getElementById("mobileMenuBtn");

  const mainNav = document.getElementById("mainNav");

  if (mobileMenuBtn && mainNav) {
    mobileMenuBtn.addEventListener("click", function () {
      mainNav.classList.toggle("active");
    });

    const navLinks = mainNav.querySelectorAll("a");

    navLinks.forEach(function (link) {
      link.addEventListener("click", function () {
        mainNav.classList.remove("active");
      });
    });
  }

  // Auto-hide flash messages

  const flashMessages = document.querySelectorAll(".flash-message");

  flashMessages.forEach(function (message) {
    setTimeout(function () {
      message.style.opacity = "0";
      message.style.transform = "translateY(-5px)";

      setTimeout(function () {
        message.remove();
      }, 300);
    }, 4000);
  });

  // Prevent accidental double form submission

  const forms = document.querySelectorAll("form");

  forms.forEach(function (form) {
    form.addEventListener("submit", function () {
      const submitButton = form.querySelector('button[type="submit"]');

      if (!submitButton) {
        return;
      }

      submitButton.dataset.originalText = submitButton.innerHTML;

      submitButton.disabled = true;

      submitButton.style.opacity = "0.65";

      submitButton.style.cursor = "not-allowed";
    });
  });
});
