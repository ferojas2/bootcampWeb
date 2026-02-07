const apiURL = "https://jsonplaceholder.typicode.com/users";

fetch(apiURL)
  .then(response => response.json())
  .then(usuarios => {
    const lista = document.getElementById("lista-usuarios");

    usuarios.forEach(usuario => {
      const li = document.createElement("li");
      li.textContent = usuario.username;
      lista.appendChild(li);
    });
  })
  .catch(error => {
    console.error("Error al obtener usuarios:", error);
  });
