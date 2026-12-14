---
name: blender-product-rendering
description: Render existing product models in Blender for studio hero shots, texture close-ups, exploded assembly stills, and product videos including cinematic exploded animations, assembly sequences, and camera walkthroughs. Deliver editable Blender scenes and verified image or video exports.
---

# Render a product in Blender

1. **Confirm the model and shots.** Use the supplied revision, brief, and finishes. Ask only for missing details that change the result. Check access to the Blender executable, model, reference library, and output folder.
2. **Consult the reference library.** Read 02_Blender_References/Blender_Reference_Index.md in the project folder. Select a reference for each requested shot. Inspect the camera, lights, and materials in editable examples using a separate session or copy. Use published visuals for framing and composition. Check permissions before reusing assets. Record what was adapted and continue with a neutral setup if references are unavailable.
3. **Build an editable working scene.** Preserve the source CAD and examples. Verify import scale, orientation, assembly placement, and surface quality. Give cameras and materials meaningful names. Use [shot recipes](references/Scene_and_Shots.md) for hero, macro and exploded views. Keep the assembled pose independently recoverable. For video, use [cinematic exploded animation](references/Cinematic_Exploded_Animation.md) for timing, keyframes, previews, frame rendering, and encoding.
4. **Preview, refine, and render.** Use the available Blender tools or the bundled helper in [Blender execution](references/Blender_Execution.md). Inspect framing, noise, material response, and part visibility before final rendering. Recheck the exported image or video at intended size.
5. **Deliver.** Return the editable Blender scene, actual renders, and a short record of model revision, scene, camera, materials, references, and assumptions. If Blender cannot run, deliver the shot plan and mark rendering pending. Label preview images.

For a general presentation, propose a three-quarter studio hero first. Add macro or exploded views when they answer a distinct question. Default to Cycles and PNG where appropriate.
