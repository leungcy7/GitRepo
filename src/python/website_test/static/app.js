const nameInput = document.querySelector("#name");
const greeting = document.querySelector("#greeting");

nameInput.addEventListener("input", () => {
  const name = nameInput.value.trim();
  greeting.textContent = name ? `Hello ${name}` : "";
});
