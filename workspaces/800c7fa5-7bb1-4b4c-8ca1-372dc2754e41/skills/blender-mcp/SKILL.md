---
name: blender-mcp
description: Claude-driven 3D scene building, lighting, animation, and preview checking in Blender via the official blender-mcp server (https://github.com/ahujasid/mcp-for-blender). Use when a video needs 3D product renders, spatial text, camera moves, procedural lighting, or 3D asset generation.
---

# Blender MCP: Autonomous 3D Scene Pipeline

Drive Blender programmatically to generate 3D assets, camera tracks, spatial titles, lighting, and renders directly into the post-production pipeline.

## Mandatory Storyboard and Contact-Sheet Gate
- Before full animation, compositing, or rendering, create a storyboard and a resized, timestamped, edge-to-edge N×M contact sheet. Never ingest or visually inspect source videos frame-by-frame.
- Format the sheet for the project: 16:9 landscape or 9:16 portrait. Keep each tile at the same aspect ratio without crop or stretch, keep UI/text legible, and place a crisp `M:SS` timestamp at the top-left of each tile. Match the supplied `sa1.jpg` layout.
- Fit the complete sampled frame/still inside its tile (`contain`); never crop or stretch it. If the source and project aspect ratios differ, use internal letterbox/pillarbox padding so the full image remains visible.
- Let tiles meet edge-to-edge without gutters or border lines; choose a compact grid and sample count that retain readable on-screen UI and text.
- Send the storyboard sheet to Ankit and wait for his explicit visual confirmation before any full editing, compositing, rendering, or animation. Low-resolution test renders also wait until this gate is cleared.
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
- Apply the mandatory storyboard/contact-sheet approval gate above before test renders or production renders for a client video.
