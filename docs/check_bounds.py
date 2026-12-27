"""Check world-space mesh bounds for the two Horrd cookware v1.0.0 archives."""
import csv
import hashlib
from pathlib import Path
import sys
import tempfile
import zipfile

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from extract import HASHES


def measure(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if 'FINISHED' not in bpy.ops.import_scene.gltf(filepath=str(path)):
        raise ValueError(f'Could not import {path.name}')
    bpy.context.view_layer.update()
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    points = [o.matrix_world @ v.co for o in meshes for v in o.data.vertices]
    bounds = [func(p[i] for p in points) * 1000 for func in (min, max) for i in range(3)]
    return bounds, sum(len(o.data.loop_triangles) for o in meshes)


def compare(folder, destination):
    with (HERE / 'cookware.csv').open(encoding='utf8', newline='') as f:
        items = list(csv.DictReader(f))
    if len({row['file'] for row in items}) != 20 or len(items) != 20:
        raise ValueError('Expected twenty distinct models')
    values = {}
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'sample.glb'
        for edition in ('detail', 'realtime'):
            archive = folder / f'horrd-cookware-{edition}.zip'
            if hashlib.sha256(archive.read_bytes()).hexdigest() != HASHES[edition]:
                raise ValueError(f'Check the version and checksum of {archive.name}')
            with zipfile.ZipFile(archive) as z:
                for row in items:
                    path.write_bytes(z.read(row['file']))
                    bounds, count = measure(path)
                    if count != int(row[edition + '_triangles']):
                        raise ValueError(f"Unexpected triangle count for {row['file']}")
                    values[edition, row['file']] = bounds
    with destination.open('x', encoding='utf8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['model', 'triangles_saved', 'max_bound_shift_mm',
                         'min_x_mm', 'min_y_mm', 'min_z_mm', 'max_x_mm',
                         'max_y_mm', 'max_z_mm', 'source_page'])
        for row in items:
            detail, realtime = (values[k, row['file']] for k in ('detail', 'realtime'))
            delta = [r - d for r, d in zip(realtime, detail)]
            saved = int(row['detail_triangles']) - int(row['realtime_triangles'])
            writer.writerow([row['model'], saved, round(max(map(abs, delta)), 3),
                             *(round(v, 3) or 0 for v in delta), row['source_page']])


if __name__ == '__main__':
    if not bpy.app.background or bpy.data.filepath:
        raise RuntimeError('Run in a fresh Blender background process without a project.')
    inputs, output = sys.argv[sys.argv.index('--') + 1:]
    compare(Path(inputs).resolve(), Path(output).resolve())
