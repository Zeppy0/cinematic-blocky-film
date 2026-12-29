"""Night-interior builder: bed, door, moon window, lamp. Original code.
Room spans x[-2.6,2.6], back wall y=1.6, camera looks from -Y.
"""
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_cast import box, mat

def build_room():
    floor_m = mat("floor", (0.16,0.11,0.08), rough=0.9)
    wall_m = mat("wall", (0.23,0.2,0.24), rough=0.95)
    wood = mat("wood", (0.3,0.18,0.1), rough=0.8)
    cloth = mat("blanket", (0.16,0.24,0.42), rough=0.95)
    white = mat("sheet", (0.75,0.74,0.7), rough=0.95)
    box("Floor", (0,0,-0.05), (5.6,4.4,0.1), floor_m, bevel=0)
    box("BackWall", (0,1.65,1.5), (5.6,0.15,3.0), wall_m, bevel=0)
    box("LeftWall", (-2.7,0,1.5), (0.15,4.4,3.0), wall_m, bevel=0)
    box("RightWall", (2.7,0,1.5), (0.15,4.4,3.0), wall_m, bevel=0)
    # bed left
    box("BedFrame", (-1.55,0.75,0.28), (1.9,1.05,0.32), wood, bevel=0.02)
    box("Mattress", (-1.55,0.75,0.5), (1.8,0.95,0.16), white, bevel=0.04)
    box("Blanket", (-1.35,0.72,0.6), (1.25,0.9,0.1), cloth, bevel=0.05)
    box("Pillow", (-2.2,0.78,0.62), (0.45,0.6,0.14), white, bevel=0.06)
    box("Headboard", (-2.48,0.75,0.75), (0.1,1.05,1.1), wood, bevel=0.02)
    # door right on back wall, slightly ajar dark gap
    box("DoorGap", (1.75,1.55,1.05), (0.95,0.06,2.1), mat("dark",(0.01,0.01,0.02)), bevel=0)
    door = box("Door", (1.42,1.42,1.05), (0.88,0.07,2.05), wood, bevel=0.015, rot=(0,0,0.32))
    box("DoorKnob", (1.05,1.3,1.02), (0.07,0.07,0.07), mat("brass",(0.6,0.45,0.15),rough=0.35), bevel=0.02)
    # moon window centre-left on back wall
    box("WindowGlow", (-0.55,1.56,1.85), (1.05,0.05,1.25),
        mat("moon",(0.55,0.65,0.85),emit=(0.45,0.58,0.9)), bevel=0)
    for dx in (-0.55,0,0.55):
        box("WinBarV", (-0.55+dx,1.52,1.85), (0.06,0.06,1.3), wood, bevel=0)
    box("WinBarH", (-0.55,1.52,1.85), (1.12,0.06,0.06), wood, bevel=0)
    # shelf + picture
    box("Shelf", (0.65,1.45,1.7), (0.9,0.22,0.05), wood, bevel=0.01)
    for i,c in enumerate([(0.6,0.2,0.15),(0.15,0.35,0.5),(0.7,0.55,0.15)]):
        box("Book", (0.38+i*0.16,1.45,1.85), (0.11,0.16,0.26), mat(f"book{i}",c), bevel=0.01)
    box("Picture", (0.7,1.55,2.35), (0.55,0.04,0.42), mat("pic",(0.35,0.42,0.5),emit=(0.05,0.07,0.1)), bevel=0.01)
    # lamp on stool right of bed
    box("Stool", (-0.35,0.95,0.3), (0.42,0.42,0.6), wood, bevel=0.02)
    bpy.ops.mesh.primitive_cone_add(radius1=0.2, radius2=0.11, depth=0.26, location=(-0.35,0.95,0.95))
    shade = bpy.context.object; shade.name = "LampShade"
    shade.data.materials.append(mat("shade",(0.9,0.65,0.3),emit=(1.0,0.55,0.18)))
    # lights: moon key through window, warm lamp practical, faint fill
    def light(name, typ, loc, energy, color, rot=(0,0,0)):
        d = bpy.data.lights.new(name, typ); d.energy = energy; d.color = color
        o = bpy.data.objects.new(name, d); o.location = loc; o.rotation_euler = rot
        bpy.context.collection.objects.link(o); return o
    import math
    light("MoonKey", 'AREA', (-0.55,1.2,2.0), 55, (0.55,0.68,1.0), (math.radians(105),0,0))
    lamp = light("LampLight", 'POINT', (-0.35,0.8,0.98), 14, (1.0,0.6,0.28))
    light("Fill", 'POINT', (0,-2.4,2.2), 5, (0.5,0.6,0.85))
    # world: near-black blue
    w = bpy.data.worlds['World']; w.use_nodes = True
    bg = w.node_tree.nodes['Background']
    bg.inputs[0].default_value = (0.012,0.018,0.04,1); bg.inputs[1].default_value = 0.55
    return {"door": door, "lamp": lamp, "shade": shade}

if __name__ == "__main__":
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
    r = build_room(); print("ROOM_OK", list(r))
