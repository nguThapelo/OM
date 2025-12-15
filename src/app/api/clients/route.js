// In-memory storage for clients
let clients = [
  {
    id: 1,
    name: "Acme Corporation",
    email: "contact@acme.com",
    phone: "+1-555-0100",
    address: "123 Business Ave",
    createdAt: new Date().toISOString(),
  },
  {
    id: 2,
    name: "TechStart Inc",
    email: "hello@techstart.io",
    phone: "+1-555-0101",
    address: "456 Innovation Blvd",
    createdAt: new Date().toISOString(),
  },
];

let nextId = 3;

export async function GET(request) {
  console.log("📥 GET /api/clients - Fetching all clients");
  console.log("Current clients in memory:", clients);

  return Response.json({
    success: true,
    data: clients,
    count: clients.length,
  });
}

export async function POST(request) {
  try {
    const body = await request.json();

    console.log("📥 POST /api/clients - Received data:");
    console.log(JSON.stringify(body, null, 2));

    const newClient = {
      id: nextId++,
      ...body,
      createdAt: new Date().toISOString(),
    };

    clients.push(newClient);

    console.log("✅ Client added successfully!");
    console.log("New client:", newClient);
    console.log("Total clients:", clients.length);
    console.log("All clients:", clients);

    return Response.json(
      {
        success: true,
        message: "Client created successfully",
        data: newClient,
      },
      { status: 201 },
    );
  } catch (error) {
    console.error("❌ Error creating client:", error);
    return Response.json(
      {
        success: false,
        error: "Failed to create client",
      },
      { status: 500 },
    );
  }
}

export async function PUT(request) {
  try {
    const body = await request.json();
    const { id, ...updates } = body;

    console.log(`📥 PUT /api/clients - Updating client ID: ${id}`);
    console.log("Update data:", JSON.stringify(updates, null, 2));

    const index = clients.findIndex((c) => c.id === id);

    if (index === -1) {
      console.log("❌ Client not found");
      return Response.json(
        {
          success: false,
          error: "Client not found",
        },
        { status: 404 },
      );
    }

    clients[index] = { ...clients[index], ...updates };

    console.log("✅ Client updated successfully!");
    console.log("Updated client:", clients[index]);

    return Response.json({
      success: true,
      message: "Client updated successfully",
      data: clients[index],
    });
  } catch (error) {
    console.error("❌ Error updating client:", error);
    return Response.json(
      {
        success: false,
        error: "Failed to update client",
      },
      { status: 500 },
    );
  }
}

export async function DELETE(request) {
  try {
    const { searchParams } = new URL(request.url);
    const id = parseInt(searchParams.get("id"));

    console.log(`📥 DELETE /api/clients - Deleting client ID: ${id}`);

    const index = clients.findIndex((c) => c.id === id);

    if (index === -1) {
      console.log("❌ Client not found");
      return Response.json(
        {
          success: false,
          error: "Client not found",
        },
        { status: 404 },
      );
    }

    const deleted = clients.splice(index, 1)[0];

    console.log("✅ Client deleted successfully!");
    console.log("Deleted client:", deleted);
    console.log("Remaining clients:", clients.length);

    return Response.json({
      success: true,
      message: "Client deleted successfully",
      data: deleted,
    });
  } catch (error) {
    console.error("❌ Error deleting client:", error);
    return Response.json(
      {
        success: false,
        error: "Failed to delete client",
      },
      { status: 500 },
    );
  }
}
