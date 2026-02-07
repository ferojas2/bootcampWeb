function registrar() {
  const usuario = document.getElementById("usuario").value;
  const password = document.getElementById("password").value;
  const edad = document.getElementById("edad").value;
  const email = document.getElementById("email").value;

  const usuarios = JSON.parse(localStorage.getItem("usuarios")) || [];

  usuarios.push({ usuario, password, edad, email });

  localStorage.setItem("usuarios", JSON.stringify(usuarios));

  document.getElementById("mensaje").textContent =
    "Usuario registrado correctamente";

  setTimeout(() => {
    window.location.href = "index.html";
  }, 1500);
}
