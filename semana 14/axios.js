const apiURL = "https://jsonplaceholder.typicode.com/users";

axios.get(apiURL)
  .then(response => {
    const usuarios = response.data;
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
