class UserController {
  constructor(model, view) {
    this.model = model;
    this.view = view;
  }

  async fetchAndDisplayUsers() {
    console.log("Controlador iniciado");

    const users = await this.model.fetchUsers();
    this.view.displayUsers(users);
  }
}
