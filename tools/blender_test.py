"""Run in a fresh background Blender process only."""
from pathlib import Path
from tempfile import mkdtemp
import bpy

if not bpy.app.background:
    raise RuntimeError("Use background mode")
root = Path(__file__).resolve().parents[1] / "local-data"
root.mkdir(exist_ok=True)
out = Path(mkdtemp(prefix="check-", dir=root))
scene = bpy.context.scene
cube = bpy.data.objects["Cube"]
cube.dimensions = (0.04, 0.025, 0.008)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
scene.unit_settings.system = 'METRIC'
scene.unit_settings.length_unit = 'MILLIMETERS'
scene.camera.location *= 0.0072
scene.camera.data.clip_start = 0.001
light = bpy.data.objects["Light"]
light.location *= 0.006
light.data.energy = 0.08
light.data.shadow_soft_size = 0.015
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = 4
scene.render.resolution_x = scene.render.resolution_y = 320
scene.render.resolution_percentage = 100
scene.render.filepath = str(out / "preview.png")
bpy.ops.wm.save_as_mainfile(filepath=str(out / "test.blend"))
bpy.ops.render.render(write_still=True)
bpy.ops.wm.open_mainfile(filepath=str(out / "test.blend"))
assert all(abs(a*1000-b)<0.001 for a,b in zip(bpy.data.objects["Cube"].dimensions,(40,25,8)))
assert (out / "preview.png").stat().st_size > 500
print("PASS", out)
