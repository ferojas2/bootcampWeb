
const mysql = require("mysql");


const conexion = mysql.createConnection({
  host: "localhost",
  user: "root",
  password: "", 
  database: "restaurante"
});


conexion.connect((error) => {
  if (error) {
    console.log("Error al conectar a la base de datos");
    console.log(error);
  } else {
    console.log("Conexión exitosa a la base de datos MySQL");
  }
});


conexion.end();
