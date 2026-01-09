frontend/script.js
function convert() {
  const file = document.getElementById("file").files[0];
  const type = document.getElementById("type").value;

  const form = new FormData();
  form.append("file", file);

  fetch(`/api/convert/${type}`, {
    method: "POST",
    body: form
  }).then(() => alert("Conversion done"));
}
