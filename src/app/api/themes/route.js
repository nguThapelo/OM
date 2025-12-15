// In-memory storage for themes
let themes = [
  {
    id: 1,
    name: "Ocean Blue",
    primaryColor: "#0EA5E9",
    secondaryColor: "#06B6D4",
    assignedUsers: ["John Doe", "Jane Smith"],
    createdAt: new Date().toISOString(),
  },
  {
    id: 2,
    name: "Forest Green",
    primaryColor: "#10B981",
    secondaryColor: "#059669",
    assignedUsers: ["Alice Johnson"],
    createdAt: new Date().toISOString(),
  },
];

let nextId = 3;

export async function GET(request) {
  console.log("📥 GET /api/themes - Fetching all themes");
  console.log("Current themes in memory:", themes);

  return Response.json({
    success: true,
    data: themes,
    count: themes.length,
  });
}

export async function POST(request) {
  try {
    const body = await request.json();

    console.log("📥 POST /api/themes - Received data:");
    console.log(JSON.stringify(body, null, 2));

    const newTheme = {
      id: nextId++,
      ...body,
      createdAt: new Date().toISOString(),
    };

    themes.push(newTheme);

    console.log("✅ Theme added successfully!");
    console.log("New theme:", newTheme);
    console.log("Total themes:", themes.length);
    console.log("All themes:", themes);

    return Response.json(
      {
        success: true,
        message: "Theme created successfully",
        data: newTheme,
      },
      { status: 201 },
    );
  } catch (error) {
    console.error("❌ Error creating theme:", error);
    return Response.json(
      {
        success: false,
        error: "Failed to create theme",
      },
      { status: 500 },
    );
  }
}

export async function PUT(request) {
  try {
    const body = await request.json();
    const { id, ...updates } = body;

    console.log(`📥 PUT /api/themes - Updating theme ID: ${id}`);
    console.log("Update data:", JSON.stringify(updates, null, 2));

    const index = themes.findIndex((t) => t.id === id);

    if (index === -1) {
      console.log("❌ Theme not found");
      return Response.json(
        {
          success: false,
          error: "Theme not found",
        },
        { status: 404 },
      );
    }

    themes[index] = { ...themes[index], ...updates };

    console.log("✅ Theme updated successfully!");
    console.log("Updated theme:", themes[index]);

    return Response.json({
      success: true,
      message: "Theme updated successfully",
      data: themes[index],
    });
  } catch (error) {
    console.error("❌ Error updating theme:", error);
    return Response.json(
      {
        success: false,
        error: "Failed to update theme",
      },
      { status: 500 },
    );
  }
}

export async function DELETE(request) {
  try {
    const { searchParams } = new URL(request.url);
    const id = parseInt(searchParams.get("id"));

    console.log(`📥 DELETE /api/themes - Deleting theme ID: ${id}`);

    const index = themes.findIndex((t) => t.id === id);

    if (index === -1) {
      console.log("❌ Theme not found");
      return Response.json(
        {
          success: false,
          error: "Theme not found",
        },
        { status: 404 },
      );
    }

    const deleted = themes.splice(index, 1)[0];

    console.log("✅ Theme deleted successfully!");
    console.log("Deleted theme:", deleted);
    console.log("Remaining themes:", themes.length);

    return Response.json({
      success: true,
      message: "Theme deleted successfully",
      data: deleted,
    });
  } catch (error) {
    console.error("❌ Error deleting theme:", error);
    return Response.json(
      {
        success: false,
        error: "Failed to delete theme",
      },
      { status: 500 },
    );
  }
}
