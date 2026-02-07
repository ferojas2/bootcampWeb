
fetch("https://jsonplaceholder.typicode.com/posts/1")
  .then(response => response.json())
  .then(data => {
    console.log("Respuesta de la REST API:");
    console.log(data);
  })
  .catch(error => {
    console.error("Error al llamar la API:", error);
  });


setTimeout(() => {
  console.log("Este mensaje aparece después de 3 segundos");
}, 3000);
