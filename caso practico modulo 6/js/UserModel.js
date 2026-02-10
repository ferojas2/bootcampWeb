class UserModel {
  constructor() {
    this.users = [];
  }

  async fetchUsers() {
    console.log("Llamando a la API...");

    const response = await fetch("https://jsonplaceholder.typicode.com/users");
    const data = await response.json();

    console.log("Usuarios recibidos:", data);

    this.users = data;
    return this.users;
  }
}
