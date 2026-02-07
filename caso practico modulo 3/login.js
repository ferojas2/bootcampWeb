function login() {
  const usuario = document.getElementById("usuario").value;
  const password = document.getElementById("password").value;

  const usuarios = JSON.parse(localStorage.getItem("usuarios")) || [];

  const existe = usuarios.find(
    u => u.usuario === usuario && u.password === password
  );

  if (existe) {
    localStorage.setItem("usuarioLogueado", usuario);
    window.location.href = "home.html";
  } else {
    document.getElementById("mensaje").textContent =
      "Usuario o contraseña incorrectos";
  }
}
