
const apiUrl = "https://jsonplaceholder.typicode.com/users";


const contenedor = document.getElementById("contenedor");


fetch(apiUrl)
    .then(response => response.json())
    .then(data => {

        
        data.forEach(usuario => {

          
            let nombre = usuario.name;
            let email = usuario.email;
            let ciudad = usuario.address.city;

          
            contenedor.innerHTML += `
                <div class="card">
                    <h3>${nombre}</h3>
                    <p>Email: ${email}</p>
                    <p>Ciudad: ${ciudad}</p>
                </div>
            `;
        });

    })
    .catch(error => {
        console.error("Error al consumir el API:", error);
    });
