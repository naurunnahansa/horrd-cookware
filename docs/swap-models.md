# Swap detailed and real-time cookware GLBs in Blender

If your close-up and interactive scene use different meshes, will a pan still sit on the same surface? We imported the [two CC0 cookware editions](https://horrd.com/packs/cc0-cookware/#downloads) in Blender 5.3.1 and measured the six outer limits of each mesh in world space. Across 20 pairs, the largest shift of any limit was **0.078 mm**, on the griddle.

| Model | Detail triangles | Real-time triangles | Largest shift |
| --- | ---: | ---: | ---: |
| [Cast iron skillet](https://horrd.com/asset/universal-home-362-collection9-cc0) | 75,136 | 31,556 | 0.005 mm |
| [Dutch oven](https://horrd.com/asset/universal-home-361-collection9-cc0) | 51,304 | 21,542 | 0.000 mm |
| [Griddle](https://horrd.com/asset/universal-home-367-collection9-cc0) | 20,588 | 8,646 | 0.078 mm |

[All 20 measurements as CSV](bounds.csv) · [File sizes and triangle counts](cookware.csv) · [Texture memory estimates](texture-memory.md)

These measurements apply to the v1.0.0 ZIPs. The source links identify the designs. The individual catalog files for the steel saucepan, sheet pan and tagine had different SHA-256 checksums from the detail archive when checked on 27 December 2026. Use the archives to reproduce the comparison.

## Keep the handle in the same place

Import each edition of `models/cast-iron-skillet.glb` into its own collection at the default transform. The files have identical names, so extract the ZIPs into separate directories. Toggle collection visibility to compare them. For a placed prop, give each collection instance the same location, rotation and scale. Avoid centering each mesh individually.

The skillet extends from −160.587 to +276.652 mm on Blender’s X axis. Its bounding box center is about 58 mm from the origin because the handle extends to one side. In both editions the bottom is at Z = 0 mm. The top changes from 74.993 to 74.988 mm. In a [Blender kitchen scene](https://horrd.com/blender/), a background skillet saves 43,580 triangles when you use the real-time file. Four visible copies save 174,320 triangles.

These bounds describe unscaled geometry. They cannot tell you if a lid fits, a handle changed shape, or a highlight looks different. Inspect the silhouette and the contact area from your final camera. Texture memory can stay the same even when the mesh gets smaller.

## Repeat the measurement

Download both GLB archives from [release v1.0.0](https://github.com/naurunnahansa/horrd-cookware/releases/tag/v1.0.0) into a folder named `downloads` at the repository root. From that root, run a fresh Blender process with no project open.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python docs/check_bounds.py -- downloads measured.csv
```

The [script](check_bounds.py) checks both archive hashes before importing their contents, resets the background scene between files and refuses to overwrite an existing CSV. It counts triangles across mesh objects and transforms each vertex to world coordinates. The six coordinate columns report the real-time bound minus the detail bound in millimetres. The largest absolute difference is calculated before rounding to 0.001 mm. A displayed zero can hide a smaller change.
