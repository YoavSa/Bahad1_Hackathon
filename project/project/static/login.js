document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("loginForm");
  const username = document.getElementById("username");
  const password = document.getElementById("password");
  const errorBox = document.getElementById("errorBox");

  form.addEventListener("submit", (e) => {
    errorBox.textContent = "";

    if (username.value.length < 7 || username.value.length > 8 || !(/^\d+$/.test(username.value))) {
      e.preventDefault();
      errorBox.textContent = "Username must be a valid personal number.";
      return;
    }

    if (password.value.length < 6) {
      e.preventDefault();
      errorBox.textContent = "Password must be at least 6 characters long.";
      return;
    }
  });
});