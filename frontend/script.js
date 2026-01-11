function convert() {
  const file = document.getElementById("file").files[0];
  const type = document.getElementById("type").value;

  const form = new FormData();
  form.append("file", file);

  fetch(`/api/convert/${type}`, {
    method: "POST",
    body: form
  })
  .then(res => res.blob())
  .then(blob => {
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "converted.pdf";
    document.body.appendChild(a);
    a.click();
    a.remove();
  });
}