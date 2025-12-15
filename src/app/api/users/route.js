// In-memory storage for users
let users = [
  {
    id: 1,
    firstName: "John",
    lastName: "Doe",
    email: "john.doe@acme.com",
    phone: "+1-555-0200",
    role: "Admin",
    clientId: 1,
    department: "IT",
    createdAt: new Date().toISOString(),
  },
  {
    id: 2,
    firstName: "Jane",
    lastName: "Smith",
    email: "jane.smith@techstart.io",
    phone: "+1-555-0201",
    role: "User",
    clientId: 2,
    department: "Marketing",
    createdAt: new Date().toISOString(),
  },
];

let nextId = 3;

export async function GET(request) {
  const { searchParams } = new URL(request.url);
  const clientId = searchParams.get("clientId");

  console.log("📥 GET /api/users - Fetching users");
  if (clientId) {
    console.log("Filter by clientId:", clientId);
  }

  let filteredUsers = users;
  if (clientId) {
    filteredUsers = users.filter((u) => u.clientId === parseInt(clientId));
  }

  console.log("Current users in memory:", filteredUsers);

  return Response.json({
    success: true,
    data: filteredUsers,
    count: filteredUsers.length,
  });
}

export async function POST(request) {
  try {
    const body = await request.json();

    console.log("📥 POST /api/users - Received data:");
    console.log(JSON.stringify(body, null, 2));

    const newUser = {
      id: nextId++,
      ...body,
      createdAt: new Date().toISOString(),
    };

    users.push(newUser);

    console.log("✅ User added successfully!");
    console.log("New user:", newUser);
    console.log("Total users:", users.length);
    console.log("All users:", users);

    return Response.json(
      {
        success: true,
        message: "User created successfully",
        data: newUser,
      },
      { status: 201 },
    );
  } catch (error) {
    console.error("❌ Error creating user:", error);
    return Response.json(
      {
        success: false,
        error: "Failed to create user",
      },
      { status: 500 },
    );
  }
}

export async function PUT(request) {
  try {
    const body = await request.json();
    const { id, ...updates } = body;

    console.log(`📥 PUT /api/users - Updating user ID: ${id}`);
    console.log("Update data:", JSON.stringify(updates, null, 2));

    const index = users.findIndex((u) => u.id === id);

    if (index === -1) {
      console.log("❌ User not found");
      return Response.json(
        {
          success: false,
          error: "User not found",
        },
        { status: 404 },
      );
    }

    users[index] = { ...users[index], ...updates };

    console.log("✅ User updated successfully!");
    console.log("Updated user:", users[index]);

    return Response.json({
      success: true,
      message: "User updated successfully",
      data: users[index],
    });
  } catch (error) {
    console.error("❌ Error updating user:", error);
    return Response.json(
      {
        success: false,
        error: "Failed to update user",
      },
      { status: 500 },
    );
  }
}

export async function DELETE(request) {
  try {
    const { searchParams } = new URL(request.url);
    const id = parseInt(searchParams.get("id"));

    console.log(`📥 DELETE /api/users - Deleting user ID: ${id}`);

    const index = users.findIndex((u) => u.id === id);

    if (index === -1) {
      console.log("❌ User not found");
      return Response.json(
        {
          success: false,
          error: "User not found",
        },
        { status: 404 },
      );
    }

    const deleted = users.splice(index, 1)[0];

    console.log("✅ User deleted successfully!");
    console.log("Deleted user:", deleted);
    console.log("Remaining users:", users.length);

    return Response.json({
      success: true,
      message: "User deleted successfully",
      data: deleted,
    });
  } catch (error) {
    console.error("❌ Error deleting user:", error);
    return Response.json(
      {
        success: false,
        error: "Failed to delete user",
      },
      { status: 500 },
    );
  }
}
