---
name: fusion-rendering
description: Create product or design-review stills in Autodesk Fusion when Blender is unavailable or the user requests Fusion rendering. Use for hero shots, material studies, orthographic views, and assembly stills.
---

# Render a finished Fusion design

Use this skill for stills when the session cannot use Blender or the user chooses Fusion. For animation, follow the Blender workflow and report when video production is pending.

1. **Identify the model and purpose.** Carry forward the modeling handoff. Confirm the design revision or configuration and the requested use, views, finishes, aspect ratio, and output location where they matter. Label inferred finishes as proposed. When the design is still a draft, show its actual state and mark it as such.
2. **Confirm an execution route.** Discover the connected Fusion tools. If they expose the needed rendering controls, use them and verify results. Otherwise use the Fusion Render workspace when interactive access is available, or the documented local Fusion Python route. Read [Fusion execution](references/Fusion_Render_Execution.md) for interface steps and API limitations. If no route can render, deliver a scene recipe with rendering pending. Identify viewport captures as previews.
3. **Prepare the scene.** Use the existing model or a render copy if appearances, visibility, or exploded positions need changes. Keep engineered geometry and physical materials intact. Set appearance, camera, lighting, and background using [scene and output guidance](references/Render_Scene_and_Review.md). Use existing geometry and actual part placement for any view presented as engineering evidence.
4. **Preview and revise.** Check the view before starting the final output. Adjust framing, lights and surfaces to make functional features legible. Inspect occlusion, reflections, clipping, scale, and unintended visible parts. Use the appearance and geometry present in Fusion.
5. **Render and inspect the exported file.** Use local rendering by default. Keep Fusion open while local jobs run. Confirm the job result, file format, pixel dimensions and alpha when requested. Open the image and inspect it at delivery size. Tell the user which views were rendered, which are previews, and what remains pending.
6. **Hand off the result.** Return the images and a concise record of model revision, view, camera, lighting, finish assumptions, renderer and output settings. Preserve the CAD handoff as the source for engineering validation.

Proposed default for a general product presentation: one three-quarter studio view with a neutral background and one orthographic view showing the most important functional interface. Use 2000 px on the long side for the final still if the user has no size requirement. Add views only where they show information the other views omit.

Example request: “Render the current Bluetooth speaker revision. Show the grille and controls in a three-quarter view and the USB port and removable panel in a rear view. Use a proposed matte charcoal finish.”
