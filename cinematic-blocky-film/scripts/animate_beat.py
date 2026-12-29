"""Animate one horror beat at 30fps: anticipation -> dread lean -> fear hold.
Acting numbers from skill spec: anticipation 4-8f, gesture 8-15f,
dread lean 30-60f, fear hold 15-30f with tremble, camera push 3-6%.
Usage: blender --background --python animate_beat.py -- --out DIR [--frames 90]
Renders PNG sequence + stills; render_preview.py encodes MP4.
"""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_cast import build_cast
from build_room import build_room

argv = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
out = argv[argv.index("--out")+1] if "--out" in argv else "/tmp/cbf-test"
frames = int(argv[argv.index("--frames")+1]) if "--frames" in argv else 90
os.makedirs(out, exist_ok=True)

bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
room = build_room(); cast = build_cast()
child, mother, ghost = cast["child"], cast["adult"], cast["ghost"]
# staging: child centre-left, mother behind-left, ghost at door right
child["root"].location = (-0.35,-0.15,0)
mother["root"].location = (-1.0,0.05,0); mother["root"].rotation_euler.z = math.radians(18)
ghost["root"].location = (1.2,0.9,0); ghost["root"].rotation_euler.z = math.radians(-14)

scene = bpy.context.scene
scene.frame_start, scene.frame_end = 1, frames
scene.render.fps = 30
scene.render.resolution_x, scene.render.resolution_y = 360, 640
scene.render.resolution_percentage = int(os.environ.get("CBF_SCALE", "100"))
import os as _os
if _os.environ.get("CBF_ENGINE") == "WORKBENCH":  # fast VM motion test only
    scene.render.engine = 'BLENDER_WORKBENCH'
    scene.display.shading.light = 'STUDIO'
    scene.display.shading.color_type = 'MATERIAL'
    scene.display.shading.show_cavity = True
elif _os.environ.get("CBF_ENGINE") == "CYCLES":  # headless VM without GPU/EGL
    scene.render.engine = 'CYCLES'; scene.cycles.samples = 12
    scene.cycles.use_denoising = True; scene.cycles.device = 'CPU'
else:  # PC with GPU: EEVEE is the delivery engine
    try: scene.render.engine = 'BLENDER_EEVEE_NEXT'
    except Exception: scene.render.engine = 'BLENDER_EEVEE'
    scene.eevee.taa_render_samples = 16
scene.render.use_motion_blur = True
scene.render.motion_blur_shutter = 0.5
scene.view_settings.view_transform = 'Filmic'
scene.view_settings.look = 'Medium High Contrast'
scene.view_settings.exposure = 0.15

cam_d = bpy.data.cameras.new("Cam"); cam_d.lens = 34
cam = bpy.data.objects.new("Cam", cam_d); bpy.context.collection.objects.link(cam)
scene.camera = cam
def look_at(obj, target):
    import mathutils
    d = mathutils.Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat('-Z','Y').to_euler()

def key(obj, frame, loc=None, rot=None):
    if loc: obj.location = loc; obj.keyframe_insert("location", frame=frame)
    if rot: obj.rotation_euler = rot; obj.keyframe_insert("rotation_euler", frame=frame)

# camera push-in ~5% + slight rise, locked target on child/ghost midpoint
for f, loc in ((1,(0.05,-5.9,1.5)), (frames,(0.12,-5.55,1.56))):
    cam.location = loc; look_at(cam, (0.25,0.3,1.0)); key(cam, f, loc=loc, rot=tuple(cam.rotation_euler))
# ghost dread lean: anticipation back 1-8f, lean 9-60f, hold tremble 61-end
g = ghost["root"]; gx, gy = 1.2, 0.9
key(g, 1, loc=(gx,gy,0.02), rot=(0,0,math.radians(-14)))
key(g, 8, loc=(gx+0.05,gy+0.04,0.02), rot=(math.radians(-2),0,math.radians(-14)))
key(g, 60, loc=(gx-0.34,gy-0.42,0.0), rot=(math.radians(7),0,math.radians(-9)))
for f in range(61, frames+1, 3):
    key(g, f, loc=(gx-0.34+0.008*math.sin(f*1.7), gy-0.42, 0.006*math.sin(f*2.3)))
# child: idle, anticipation dip, cover-mouth arm raise 30-45f, fear hold tremble
c = child["root"]
key(c, 1, loc=(-0.35,-0.15,0)); key(c, 24, loc=(-0.35,-0.15,-0.015))
key(c, 45, loc=(-0.38,-0.2,0))
for f in range(46, frames+1, 3):
    key(c, f, loc=(-0.38+0.006*math.sin(f*2.1),-0.2,0.004*math.sin(f*2.9)))
for arm, sign in ((child["armL"],1),(child["armR"],-1)):
    key(arm, 1, rot=(0,0,sign*0.08)); key(arm, 30, rot=(0,0,sign*0.08))
    key(arm, 45, rot=(math.radians(-128),0,sign*-0.35))  # hands to mouth
    key(arm, frames, rot=(math.radians(-124),0,sign*-0.33))
key(child["head"], 1, rot=(0,0,0)); key(child["head"], 30, rot=(0,0,math.radians(-16)))
key(child["head"], 60, rot=(math.radians(-6),0,math.radians(-20)))
# mother protective reach late
key(mother["armR"], 1, rot=(0,0,-0.08)); key(mother["armR"], 62, rot=(0,0,-0.08))
key(mother["armR"], 78, rot=(math.radians(-72),0,-0.5))
# lamp flicker: steady, dip at reveal, recover
lamp_d = room["lamp"].data
for f,e in ((1,14),(52,14),(56,4),(60,16),(64,7),(70,14),(frames,13)):
    lamp_d.energy = e; lamp_d.keyframe_insert("energy", frame=f)
# ease everything (bezier default) + save blend
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out,"beat.blend"))
scene.render.filepath = os.path.join(out,"frame_")
scene.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(animation=True)
print("ANIMATE_OK frames", frames, "out", out)
