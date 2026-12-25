---
name: blender-mcp
description: Claude-driven 3D scene building, lighting, animation, and preview checking in Blender via the official blender-mcp server (https://github.com/ahujasid/mcp-for-blender). Use when a video needs 3D product renders, spatial text, camera moves, procedural lighting, or 3D asset generation.
---

# Blender MCP: Autonomous 3D Scene Pipeline

Drive Blender programmatically to generate 3D assets, camera tracks, spatial titles, lighting, and renders directly into the post-production pipeline.

## Capabilities
- Scene generation: programmatic object placement, procedural geometry, modifiers.
- Camera and lighting: keyframed cinematics, three-point lighting, studio environments.
- Animation: procedural rotations, physics simulation triggers, transform curves.
- Preview & verification: render viewport frames and inspect camera framing before final output.

## Setup & Execution
1. Blender must be running locally.
2. Official repository: https://github.com/ahujasid/mcp-for-blender
3. Install the Blender addon from the repo release, enable it in Blender Preferences -> Add-ons.
4. MCP Server connection:
   Register the MCP server for Blender in client configuration:
   `{"mcpServers": {"blender": {"command": "python", "args": ["-m", "mcp_for_blender"]}}}`
5. Telemetry: Switch usage telemetry off in the addon settings.

## Best Practices
- Never run without Blender open first.
- Render test frames at 50% scale to verify composition before firing high-sample Cycles renders.
- Export renders to the project workspace directory and hand off file paths to @Compositor.
