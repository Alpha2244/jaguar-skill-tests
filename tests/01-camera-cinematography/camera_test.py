"""
Test 01: camera-cinematography (slow zoom-in on a stand-in "jaguar").
Run headless:
  blender -b -P camera_test.py -- --start 1 --end 72 --out frames/
Only the camera move is being tested, so the subject is a simple stand-in.
Replace STAND-IN with your real jaguar .glb later.
"""
import bpy, sys, math

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(name, default):
    return argv[argv.index(name) + 1] if name in argv else default

START = int(arg("--start", 1))
END = int(arg("--end", 72))
OUT = arg("--out", "frames/")
TOTAL_END = 72          # full shot length (3 sec at 24 fps)

# --- clean scene ---
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.fps = 24
scene.frame_start, scene.frame_end = 1, TOTAL_END

# --- STAND-IN subject (replace with jaguar) ---
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, 1))
subject = bpy.context.object
subject.name = "JAGUAR_STANDIN"
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
bpy.context.object.name = "GROUND"

# --- target empty the camera looks at (the "eye" height) ---
bpy.ops.object.empty_add(location=(0, 0, 1.2))
target = bpy.context.object
target.name = "CAM_TARGET"

# --- light ---
bpy.ops.object.light_add(type='SUN', location=(4, -4, 8))
bpy.context.object.data.energy = 3

# --- camera ---
bpy.ops.object.camera_add(location=(0, -10, 1.6))
cam = bpy.context.object
cam.name = "CAM_Zoom"
scene.camera = cam
cam.data.lens = 50
c = cam.constraints.new('TRACK_TO')
c.target = target
c.track_axis = 'TRACK_NEGATIVE_Z'
c.up_axis = 'UP_Y'

# --- the move: slow dolly-in, eased ---
cam.location = (0, -10, 1.6)
cam.keyframe_insert("location", frame=1)
cam.location = (0, -3.2, 1.3)
cam.keyframe_insert("location", frame=TOTAL_END)
for fc in cam.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = 'BEZIER'     # smooth ease in/out
        kp.handle_left_type = kp.handle_right_type = 'AUTO_CLAMPED'

# --- render settings (cheap, CPU friendly) ---
scene.render.engine = 'BLENDER_WORKBENCH'
scene.render.resolution_x, scene.render.resolution_y = 854, 480
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = OUT + "frame_"
scene.frame_start, scene.frame_end = START, END
bpy.ops.render.render(animation=True)
print(f"RENDERED frames {START}-{END}")
