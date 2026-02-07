// URL pública de ejemplo
const API_URL = "https://jsonplaceholder.typicode.com/todos/1";

// Función que obtiene datos de la API y los muestra en el HTML
async function llamarApi() {
  const resultadoDiv = document.getElementById("resultado");
  resultadoDiv.innerHTML = "Cargando datos... ⏳";

  try {
    const respuesta = await fetch(API_URL);
    if (!respuesta.ok) throw new Error(`Error HTTP: ${respuesta.status}`);

    const data = await respuesta.json();
    console.log("Datos de la API:", data);

    // Mostrar datos en el HTML
    resultadoDiv.innerHTML = `
      <h3>Respuesta de la API:</h3>
      <pre>${JSON.stringify(data, null, 2)}</pre>
    `;

    // Después de 3 segundos, mostrar un mensaje con setTimeout
    setTimeout(() => {
      const mensaje = document.createElement("p");
      mensaje.textContent = "✅ Mensaje mostrado después de 3 segundos.";
      mensaje.style.color = "green";
      resultadoDiv.appendChild(mensaje);
    }, 3000);
  } catch (error) {
    resultadoDiv.innerHTML = `<p style="color:red;">Error: ${error.message}</p>`;
    console.error("Error al llamar la API:", error);
  }
}
