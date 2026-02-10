$(document).ready(function () {
  console.log("Página cargada");

  const model = new UserModel();
  const view = new UserView();
  const controller = new UserController(model, view);

  controller.fetchAndDisplayUsers();
});
