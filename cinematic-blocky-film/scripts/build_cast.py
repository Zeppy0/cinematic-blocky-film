"""Blocky cast builder for cinematic-blocky-film (original code).
Proportions: child 4 heads, adult 6 heads, ghost 7 heads.
Run inside Blender: blender --background --python build_cast.py
Or import build_cast() from animate_beat.py.
Front of characters faces -Y (toward a camera at negative Y).
"""
import bpy, math

def mat(name, rgb, rough=0.65, emit=None, alpha=1.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    m.diffuse_color = (*rgb, alpha)  # Workbench MATERIAL colour
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*rgb, 1)
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Alpha"].default_value = alpha
    if emit:
        bsdf.inputs["Emission Color"].default_value = (*emit, 1)
        bsdf.inputs["Emission Strength"].default_value = 1.6
    if alpha < 1:
        m.surface_render_method = 'DITHERED'
    return m

def box(name, loc, scale, material, parent=None, bevel=0.02, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        mod = o.modifiers.new("soft", 'BEVEL'); mod.width = bevel; mod.segments = 2
    if material: o.data.materials.append(material)
    if parent:
        bpy.context.view_layer.update()
        o.parent = parent
        o.matrix_parent_inverse = parent.matrix_world.inverted()
    return o

def limb(name, pivot, length, width, material, parent):
    """Box hanging down from pivot; rotate object to swing from shoulder/hip."""
    o = box(name, pivot, (width, width, length), material, parent, bevel=0.015)
    # shift mesh down so origin stays at pivot
    for v in o.data.vertices: v.co.z -= length / 2
    return o

def character(name, x, heads, skin, shirt, pants, hair_rgb, ghost=False):
    """heads: total height in head-units. Head unit = 0.22 m."""
    u = 0.22; H = heads * u
    root = bpy.data.objects.new(name, None); root.location = (x, 0, 0)
    bpy.context.collection.objects.link(root)
    skin_m = mat(name+"_skin", skin, alpha=0.92 if ghost else 1)
    shirt_m = mat(name+"_shirt", shirt, alpha=0.9 if ghost else 1)
    pants_m = mat(name+"_pants", pants)
    hair_m = mat(name+"_hair", hair_rgb, rough=0.9)
    dark = mat("face_dark", (0.02,0.02,0.03), rough=0.4)
    leg_len = H*0.38; torso_len = H*0.34; head = u
    hip_z = leg_len; shoulder_z = leg_len + torso_len
    parts = {"root": root}
    for s, sx in (("L",-1),("R",1)):
        parts["leg"+s] = limb(f"{name}_leg{s}", (x+sx*u*0.32,0,hip_z), leg_len, u*0.42, pants_m, root)
        parts["arm"+s] = limb(f"{name}_arm{s}", (x+sx*u*0.78,0,shoulder_z-0.03), H*0.34, u*0.34, shirt_m, root)
    parts["torso"] = box(name+"_torso", (x,0,hip_z+torso_len/2), (u*1.25,u*0.62,torso_len), shirt_m, root, 0.03)
    head_o = box(name+"_head", (x,0,shoulder_z+head/2), (u*0.95,u*0.9,head), skin_m, root, 0.045)
    parts["head"] = head_o
    # face on -Y side: eyes + mouth (ghost: hollow eyes, grin)
    eye_m = mat("ghost_eye",(0,0,0),emit=(0.25,0,0)) if ghost else dark
    for sx in (-1,1):
        box(name+"_eye", (x+sx*u*0.22,-u*0.46,shoulder_z+head*0.58), (u*0.13,0.012,u*0.2 if ghost else u*0.16), eye_m, root, 0.004)
    box(name+"_mouth", (x,-u*0.46,shoulder_z+head*0.28), (u*(0.42 if ghost else 0.24),0.012,u*0.07), dark, root, 0.004)
    # hair cap; ghost gets floor-length sheet behind
    box(name+"_hair", (x,u*0.06,shoulder_z+head*0.94), (u*1.02,u*0.98,u*0.3), hair_m, root, 0.04)
    if ghost:
        box(name+"_hairlong", (x,u*0.34,H*0.52), (u*1.05,u*0.22,H*0.92), hair_m, root, 0.03)
        bpy.ops.mesh.primitive_cone_add(radius1=u*1.15, radius2=u*0.55, depth=H*0.72,
                                        location=(x,0,H*0.36))
        dress = bpy.context.object; dress.name = name+"_dress"
        dress.data.materials.append(shirt_m)
        bpy.context.view_layer.update(); dress.parent = root
        dress.matrix_parent_inverse = root.matrix_world.inverted()
        parts["dress"] = dress
    return parts

def build_cast():
    return {
        "child": character("Kabir", -0.85, 4, (0.72,0.5,0.36), (0.85,0.62,0.12), (0.16,0.22,0.5), (0.05,0.04,0.04)),
        "adult": character("Mother", 0.0, 6, (0.68,0.46,0.33), (0.45,0.14,0.3), (0.3,0.1,0.22), (0.08,0.05,0.04)),
        "ghost": character("Ghost", 0.95, 7, (0.82,0.84,0.8), (0.75,0.76,0.72), (0.6,0.6,0.58), (0.01,0.01,0.015), ghost=True),
    }

if __name__ == "__main__":
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
    cast = build_cast()
    print("CAST_OK", {k: round(v["head"].location.z,2) for k,v in cast.items()})
