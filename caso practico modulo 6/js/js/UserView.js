class UserView {
  constructor() {
    this.userListContainer = $("#user-list");
  }

  displayUsers(users) {
    console.log("Mostrando usuarios...");

    this.userListContainer.empty();

    users.forEach(user => {
      const card = `
        <div style="border:1px solid #000; margin:10px; padding:10px;">
          <h3>${user.name}</h3>
          <p>Email: ${user.email}</p>
          <p>Ciudad: ${user.address.city}</p>
        </div>
      `;
      this.userListContainer.append(card);
    });
  }
}
