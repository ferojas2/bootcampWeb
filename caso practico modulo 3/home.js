const usuario = localStorage.getItem("usuarioLogueado");

document.getElementById("bienvenida").textContent =
  "Bienvenido " + usuario;

// PETICIÓN GET
function peticionGet() {
  fetch("https://jsonplaceholder.typicode.com/users")
    .then(res => res.json())
    .then(data => {
      document.getElementById("resultado").textContent =
        JSON.stringify(data, null, 2);
    });
}

// PETICIÓN POST
function peticionPost() {
  fetch("https://jsonplaceholder.typicode.com/posts", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      title: "Post de prueba",
      body: "Contenido del post",
      userId: 1
    })
  })
    .then(res => res.json())
    .then(data => {
      document.getElementById("resultado").textContent =
        JSON.stringify(data, null, 2);
    });
}
