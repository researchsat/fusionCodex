# Blender execution

Use Blender controls exposed to the session or build the scene with local Blender Python. Check the installed version before generating import or scene code. On macOS the executable may be at /Applications/Blender.app/Contents/MacOS/Blender. Save the scene to a new output path before rendering. Use a separate file or separate object transforms for the exploded scene.

## Render a prepared scene

Run the [bundled helper](../scripts/render_still.py) with Blender. Use the full script path outside the skill directory. For example:

    blender --background --disable-autoexec product.blend --python-exit-code 1 --python scripts/render_still.py -- --scene Studio --camera Hero --output renders/hero.png

Pass --max-side 640 --samples 16 for a quick Cycles preview. Omit them for the scene's original resolution and sampling. The helper uses the chosen scene and camera, writes and reads back a PNG, and leaves the saved Blender scene intact. The studio and camera must already exist. Use a fresh output path for each render.

Check the live output visually. Record pixel dimensions, renderer, source revision, scene, camera, finish assumptions, and which references informed the shot. For transparent output, inspect alpha against a light and a dark background. Keep dependencies alongside the editable scene or pack them when reuse terms permit. If GPU rendering fails, diagnose it and try CPU when practical. Report missing execution capability rather than claiming a render was created.

[Blender rendering from the command line](https://docs.blender.org/manual/en/latest/advanced/command_line/render.html) · [Cycles GPU support](https://projects.blender.org/blender/blender-manual/src/branch/main/manual/render/cycles/gpu_rendering.rst?display=rendered)
