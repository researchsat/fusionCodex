# Fusion rendering execution

Open this reference when producing images in Autodesk Fusion or preparing a scene recipe for a user to run.

## Interactive route

1. Open the intended Fusion revision or render copy and switch from **Design** to **Render**. Confirm component visibility and the active configuration.
2. Use **Setup → Appearance** and **Scene Settings** for the materials, environment, ground, exposure and camera. Adjust the framing in the viewport and record the camera orientation or save a reusable view when supported.
3. Use **In-Canvas Render** for a quick lighting and finish review. Judge framing early at the requested aspect ratio. Screen-based in-canvas output is limited by the viewport.
4. For the final file, use **Render → Render**, choose the available local renderer, and set the output dimensions, quality and alpha where supported. Track the result in the Rendering Gallery. Open the completed result and save it in the required format. Check the exported file itself.

[Autodesk local rendering](https://help.autodesk.com/cloudhelp/ENU/Fusion-Render/files/GUID-AFA42779-F9EB-4586-9DC2-A658646C0294.htm) · [Autodesk in-canvas and Gallery tutorial](https://help.autodesk.com/cloudhelp/ENU/Fusion-Render/files/GUID-24DC51D8-DC8C-4CE6-9574-B3CDE4EA2458.htm)

## Connected tools and Fusion Python

- **MCP.** A desktop Fusion connection is transport. Discover what tools the active session exposes, then check which scene controls and output paths those tools support. Confirm the target design before settings changes. [Autodesk Fusion MCP documentation](https://help.autodesk.com/view/ADSKMCP/ENU/?guid=ADSKMCP_FusionDesktopMcp_autodesk_fusion_mcp_server_html)
- **Fusion Python.** For a supported design, use `design.renderManager`. Its documented properties include `sceneSettings`, `inCanvasRendering`, and `rendering`. Use the Autodesk render API sample as a reference for configuring and monitoring a local still. Leave out the sample's animation loop and geometry parameter edits when producing a still. [RenderManager](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_RenderManager.htm) · [Autodesk rendering sample](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/RenderSample_Sample.htm)
- **Final local render.** Use `rendering.startLocalRender(absolute_filename, camera)` with a valid local filename and keep Fusion open. Check the returned `RenderFuture` for the job state and progress. Confirm final state, output existence, image dimensions and readable pixels after the job. If the requested size uses a custom aspect ratio or explicit transparency, consult the installed version's rendering properties and confirm them in the saved file. The current method documentation requires a local filename. [Local render method](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Rendering_startLocalRender.htm) · [Rendering settings](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Rendering.htm) · [RenderFuture](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_RenderFuture.htm)
- **Failure recovery.** If rendering fails, capture the status and inspect the destination, available renderer, document type, camera and settings. Retry when a specific cause is corrected. Use an unused output path for the retry if a partial file exists. Save a labeled viewport preview or provide a scene recipe when final rendering remains unavailable.

## Scene recipe when execution is pending

Record the actual or requested model revision, visibility and configuration, finish per component, camera orientation and lens, environment name and rotation, brightness and exposure, ground and background, camera framing, output format and dimensions, and proposed filename. Mark settings that require visual tuning and say which execution capability was missing. A scene recipe is ready for a Fusion operator to run and review.
