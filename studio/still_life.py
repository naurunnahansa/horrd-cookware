"""Build a tabletop still life in a fresh Blender file from the three bundled GLBs.

Run from the repository root using Blender in background mode. See README.md.
All placement is in metres. No third-party plug-ins, fonts or HDRI downloads.
"""
from pathlib import Path
from math import radians
from random import Random
import argparse
import sys

import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
parser = argparse.ArgumentParser()
parser.add_argument('--out', type=Path, default=Path('still-life.png'))
parser.add_argument('--blend', type=Path)
parser.add_argument('--width', type=int, default=1920)
parser.add_argument('--samples', type=int, default=64)
args = parser.parse_args(argv)
root = Path(__file__).resolve().parents[1]
rng = Random(128)
if not bpy.app.background:
    raise RuntimeError("Run in a separate Blender background process to preserve your open scene.")
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = args.samples
scene.cycles.use_denoising = True
scene.cycles.max_bounces = 6
scene.cycles.sample_clamp_indirect = 8
scene.render.resolution_x = args.width
scene.render.resolution_y = round(args.width * 9/16)
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = str(args.out.resolve())
scene.render.film_transparent = False
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'
scene.world = bpy.data.worlds.new('Daylight')
scene.world.use_nodes = True
sky = scene.world.node_tree.nodes.get('Background')
sky.inputs['Color'].default_value = (0.84, 0.90, 1.0, 1)
sky.inputs['Strength'].default_value = .25

def add_model(slug, x, y, angle):
    old = set(scene.objects)
    bpy.ops.import_scene.gltf(filepath=str(root/'public'/'models'/(slug+'.glb')))
    items = set(scene.objects) - old
    points = [obj.matrix_world @ v.co for obj in items if obj.type == 'MESH' for v in obj.data.vertices]
    low = Vector([min(point[i] for point in points) for i in range(3)])
    high = Vector([max(point[i] for point in points) for i in range(3)])
    pivot = bpy.data.objects.new(slug, None)
    scene.collection.objects.link(pivot)
    for obj in items:
        if not obj.parent:
            obj.parent = pivot
            obj.location -= Vector(((low.x+high.x)/2, (low.y+high.y)/2, low.z))
    pivot.location = (x, y, 0.00005)
    pivot.rotation_euler.z = radians(angle)

def finish(name, color, roughness, scale=0, strength=.08):
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    nodes, links = material.node_tree.nodes, material.node_tree.links
    shader = nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value = (*color,1)
    shader.inputs['Roughness'].default_value = roughness
    if scale:
        tex = nodes.new('ShaderNodeTexCoord')
        noise = nodes.new('ShaderNodeTexNoise')
        noise.inputs['Scale'].default_value = scale
        noise.inputs['Detail'].default_value = 4
        links.new(tex.outputs['Object'], noise.inputs['Vector'])
        bump = nodes.new('ShaderNodeBump')
        bump.inputs['Strength'].default_value = strength
        bump.inputs['Distance'].default_value = .0012
        links.new(noise.outputs['Fac'], bump.inputs['Height'])
        links.new(bump.outputs[0], shader.inputs['Normal'])
        ramp = nodes.new('ShaderNodeValToRGB')
        for element, level, gain in zip(ramp.color_ramp.elements, (.33,.69), (.76,1.15)):
            element.position = level
            element.color = (*[channel*gain for channel in color],1)
        links.new(noise.outputs['Fac'],ramp.inputs['Fac'])
        links.new(ramp.outputs['Color'],shader.inputs['Base Color'])
    return material

def slab(name, dims, location, material, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    obj.data.materials.append(material)
    if bevel:
        mod = obj.modifiers.new('Soft edge', 'BEVEL')
        mod.width, mod.segments = bevel, 4
        mod.harden_normals = True
        obj.modifiers.new('Weighted corners', 'WEIGHTED_NORMAL')
    return obj

def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat('-Z', 'Y').to_euler()

def light(name, pos, power, size, color, target, height=None):
    data = bpy.data.lights.new(name, 'AREA')
    data.energy, data.size, data.color = power, size, color
    if height:
        data.shape = 'RECTANGLE'
        data.size_y = height
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = pos
    aim(obj, target)

add_model('mixing-bowl-nest', -.282, -.106, 12)
add_model('tagine', -.036, .18, 2)
add_model('dutch-oven', .237, -.075, -15)

stone = finish('Honed limestone', (.57,.48,.35),.62,390,.23)
grout = finish('Lime plaster', (.56,.54,.46),.88)
glazes = [finish('Celadon '+str(i), (.15*factor,.23*factor,.18*factor),.24,20,.23)
          for i,factor in enumerate([.86,.93,1,1.06,1.11])]
slab('Counter', (3,1.8,.049), (0,-.4,-.0245),stone,.004)
slab('Grout', (3,.02,1.6), (0,.422,.80),grout)
for x in range(-10,11):
    for z in range(4):
        slab('Glazed tile', (.089,.012,.178), (x*.091,.411,.090+z*.18),
             rng.choice(glazes), .0025)

# A cross-cut board leans against the splashback. Stretch the grain vertically.
wood = finish('Oiled oak', (.34,.166,.054), .46, 170, .12)
nodes, links = wood.node_tree.nodes, wood.node_tree.links
mapping = nodes.new('ShaderNodeMapping')
mapping.inputs['Scale'].default_value = (1, 1, .065)
links.new(nodes.get('Texture Coordinate').outputs['Object'],mapping.inputs['Vector'])
links.new(mapping.outputs['Vector'], nodes.get('Noise Texture').inputs['Vector'])
board = slab('Board', (.236,.025,.308), (-.408,.345,.14945), wood, .011)
board.rotation_euler.x = radians(-15)
board.rotation_euler.z = radians(-2)
bpy.context.view_layer.update()
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=.014, depth=.1,
                                   location=board.matrix_world @ Vector((-.075,0,.113)),
                                   rotation=(radians(75),0,radians(-2)))
hole = bpy.context.object
hole.name = 'Finger hole'
hole.hide_render = True
hole.display_type = 'WIRE'
cut = board.modifiers.new('Finger hole','BOOLEAN')
cut.object, cut.operation = hole, 'DIFFERENCE'
# Tall softboxes give the glazed surfaces a pair of reflected window edges.
light('North window', (-.84,-.50,1.04),8,.65,(1,.91,.80),(0,.02,.07),1.06)
light('Cool bounce', (.85,-.05,.56),4,.32,(.85,.92,1),(0,0,.05),.76)
light('Ceiling', (.14,.31,1.28),4,.85,(1,.90,.76),(0,.03,0))
sun = bpy.data.lights.new('Low sun', 'SUN')
sun.energy = 8.5
sun.color = (1,.83,.63)
sun.angle = radians(2.15)
sun_obj = bpy.data.objects.new('Low sun',sun)
scene.collection.objects.link(sun_obj)
sun_obj.location = (-1,-.70,.79)
aim(sun_obj,(0,0,0))
for pos in (-.95,-.61,-.225):
    mullion = slab('Off-camera window frame', (.03,.095,1.8),(-.88,pos,.60),grout)
    mullion.visible_camera = False
    mullion.rotation_euler.x = radians(1)
camera = bpy.data.cameras.new("Still life")
cam = bpy.data.objects.new("Still life",camera)
scene.collection.objects.link(cam)
cam.location = (-.19,-1.53,.775)
aim(cam,(-.026,.062,.107))
camera.lens = 58
scene.camera = cam

camera.dof.use_dof = True
camera.dof.focus_distance = (cam.location - Vector((-.01, .035, .10))).length
camera.dof.aperture_fstop = 4.8
if args.blend:
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(args.blend.resolve()))
bpy.ops.render.render(write_still=True)
