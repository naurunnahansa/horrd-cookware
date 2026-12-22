"""Build a contact sheet from either version 1.0.0 release archive.

Use Blender in a fresh background process. Each model is framed independently.
This script reads only the 20 GLBs in the verified ZIP and never runs scripts
from the archive. See the repository README for the Blender command.
"""
from math import radians, sin, cos
from pathlib import Path
from mathutils import Vector, Matrix
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import hashlib, re, sys, bpy

if not bpy.app.background:
    raise RuntimeError("Use a new Blender background process")
args = sys.argv[sys.argv.index('--')+1:]
bundle = Path(args[0]).resolve()
digests = {
    'f268b2bd2fd377909fcb4d8c48d4684ce9ee3246ab178fbc153e93566c691922',
    '4a8fc141e5b544f5abb11acbd4f715b59cbfb2927d508ac9d3ede8fd5d275e60'
}
if hashlib.sha256(bundle.read_bytes()).hexdigest() not in digests:
    raise ValueError('Expected the real-time or detail ZIP from release v1.0.0')
tmp = TemporaryDirectory()
files = []
with ZipFile(bundle) as archive:
    for name in archive.namelist():
        if re.fullmatch(r'models/[a-z0-9-]+\.glb',name):
            target = Path(tmp.name) / Path(name).name
            target.write_bytes(archive.read(name))
            files.append(target)
assert len(files)==len(set(files))==20
assert all(p.is_file() and p.suffix=='.glb' for p in files)
out = Path(args[1]).resolve()
if out.suffix.lower()!='.jpg' or out.exists():
    raise ValueError('Give a new .jpg output path')
draft='--proof' in args
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=6 if draft else 52
scene.cycles.use_denoising=True
scene.cycles.max_bounces=8
scene.cycles.sample_clamp_indirect=7
scene.render.resolution_x=600 if draft else 1200
scene.render.resolution_y=400 if draft else 800
scene.render.resolution_percentage=100
scene.render.image_settings.file_format='JPEG'
scene.render.image_settings.color_mode='RGB'
scene.render.image_settings.quality=95
scene.render.filepath=str(out)
for name in dir(scene.render):
    if name.startswith('use_stamp') and isinstance(getattr(scene.render,name),bool):
        setattr(scene.render,name,False)
scene.world=bpy.data.worlds.new('Soft daylight')
scene.world.use_nodes=True
env=scene.world.node_tree.nodes.get('Background')
env.inputs['Color'].default_value=(.86,.91,1,1)
env.inputs['Strength'].default_value=.25
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
angle=radians(34)
def aimed(data,loc):
    o=bpy.data.objects.new(data.name,data)
    scene.collection.objects.link(o)
    o.location=loc
    o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o

camera=bpy.data.cameras.new('Compare editions')
camera.type='ORTHO'
camera.ortho_scale=12
scene.camera=aimed(camera,(0,-30*cos(angle),30*sin(angle)))
for i,(loc,size,energy,color) in enumerate([
    ((-6,-5,11),7,1920,(1,.913,.83)),
    ((5,3,8),6,800,(.90,.95,1)),
    ((-2,7,6),4,620,(1,.95,.87))
]):
    light=bpy.data.lights.new('Window '+str(i),'AREA')
    light.energy,light.size,light.color=energy,size,color
    aimed(light,loc)

# Dark cards outside the crop give unpainted steel a readable edge.
dark=bpy.data.materials.new('Studio flags')
dark.diffuse_color=(.004,.004,.005,1)
for x in [-7,7]:
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x,0,1.7), rotation=(0,radians(90),0))
    flag=bpy.context.object
    flag.scale=(3.4,19,1)
    flag.visible_shadow=False
    flag.data.materials.append(dark)
bpy.ops.mesh.primitive_plane_add(size=100)
mat=bpy.data.materials.new('Paper')
mat.diffuse_color=(.68,.651,.59,1)
mat.roughness=.9
bpy.context.object.data.materials.append(mat)
for i,src in enumerate(files):
    prev=set(scene.objects)
    assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(src))
    new=set(scene.objects)-prev
    assert new and all(o.type in ('EMPTY','MESH') for o in new)
    bpy.context.view_layer.update()
    rotate=Matrix.Rotation(radians(-25 if i%2==0 else 25),4,'Z')
    pts=[(rotate@o.matrix_world)@v.co for o in new if o.type=='MESH' for v in o.data.vertices]
    lo=min(q.z for q in pts)
    xx=[q.x for q in pts]
    yy=[q.y*sin(angle)+(q.z-lo)*cos(angle) for q in pts]
    scale=min(1.98/(max(xx)-min(xx)),1.64/(max(yy)-min(yy)))
    tx=(i%5-2)*2.4 - (max(xx)+min(xx))*scale/2
    ty=((1.5-i//5)*2 - (max(yy)+min(yy))*scale/2)/sin(angle)
    transform=Matrix.Translation((tx,ty,.0002-lo*scale))@Matrix.Scale(scale,4)@rotate
    for obj in new:
        if obj.parent is None:
            obj.matrix_world=transform@obj.matrix_world
    bpy.context.view_layer.update()
assert not [im for im in bpy.data.images if im.source=='FILE' and not im.packed_file and not Path(bpy.path.abspath(im.filepath)).exists()]
bpy.ops.render.render(write_still=True)
tmp.cleanup()
