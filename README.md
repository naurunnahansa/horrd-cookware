# Cookware in Three.js and Blender

Try three CC0 kitchen props at real scale. Lift the Dutch oven lid, separate nested bowls or take the cover off a tagine. The viewer and Blender scene use the same geometry. The browser previews use lighter textures. They work locally without an API key, account or external textures.

[**Open the interactive studio**](https://horrd.com/packs/cc0-cookware/studio/) · [Browse all 20 models and editable sources](https://horrd.com/packs/cc0-cookware/)

![Blender Cycles still life with a ceramic bowl set, tagine and green Dutch oven](public/still-life.webp)

## Blender Asset Browser library

[Download all 20 collection assets](https://github.com/naurunnahansa/horrd-cookware/releases/download/v1.1.0/horrd-cookware-blender.zip) · [Installation and editing](docs/library.md)

Drag a pot, pan or baking tray into a Blender scene at real scale. The three catalogs use the detail GLBs with packed textures and individual previews. Open the included scene for a lit overview. Tested in Blender 5.3.1. The [individual source files](https://horrd.com/packs/cc0-cookware/) retain the original modeling projects.

![All twenty cookware models arranged on a counter](docs/library.png)

## Download the GLB editions

Both editions contain the same cookware designs. Each ZIP includes one GLB and one preview per design, a CC0 notice and a manifest with dimensions in millimetres, byte sizes and SHA-256 hashes. Pick either edition.

| Edition | Download | Total triangles | Suggested use |
| --- | ---: | ---: | --- |
| [Real-time](https://github.com/naurunnahansa/horrd-cookware/releases/download/v1.0.0/horrd-cookware-realtime.zip) | 68.4 MB | 527,748 | Interactive scenes and browser previews |
| [Detail](https://github.com/naurunnahansa/horrd-cookware/releases/download/v1.0.0/horrd-cookware-detail.zip) | 85.8 MB | 1,234,162 | Close-ups and still renders |

[Compare all 20 models by triangle count and file size](docs/choose-cookware.md) or [download the measurements as CSV](docs/cookware.csv). The worked example fits three pots and pans into a 60,000-triangle budget.

[Check the fit of both GLB editions in Blender](docs/swap-models.md). The real-time skillet saves 43,580 triangles and keeps the same base height. Reproduce the comparison for all 20 models with the included script.

[Plan a custom cookware set](docs/edition-planner.html) by downloading the raw HTML file and opening it in your browser. Choose detail, real-time or skip for each of the 20 props. The planner totals the unpacked files, triangles and estimated texture memory and lists the filenames to copy from each archive.

[Estimate GLB texture memory offline](docs/texture-memory.md) with a browser calculator. Switching just the wok, sheet pan and roaster saves an estimated 74.67 MiB with RGBA8 mipmaps across the full set.

[Can you fit the GLB into 5 MB?](docs/texture-memory.md#can-i-get-a-glb-under-5-mb-by-reducing-triangles) The real-time sheet pan misses by 23,796 bytes. The tagine has over 9 MB of images alone. Try the [local GLB counter](https://naurunnahansa.github.io/horrd-plugin/glb-counter/) with your own files or compare image data with the included Python script.

[Verify either ZIP](https://github.com/naurunnahansa/horrd-cookware/releases/download/v1.0.0/SHA256SUMS.txt) with `shasum -a 256 filename.zip`. GitHub's automatic source archives contain the three examples below. The full editions are separate release assets.

![Twenty kitchen models, from the Dutch oven to the tagine, rendered in Blender](docs/horrd-cookware-grid.jpg)

Each item is framed independently. Read the manifest for actual dimensions or [render this comparison yourself](#render-the-full-set).

### Can a frying pan and mixing bowls fit under 100,000 triangles?

Yes. Choose the real-time editions of the [cast iron frying pan](https://horrd.com/asset/universal-home-362-collection9-cc0) and [nested mixing bowls](https://horrd.com/asset/universal-home-371-collection9-cc0). In the real-time ZIP, extract `models/cast-iron-skillet.glb` and `models/mixing-bowl-nest.glb`. The pair leaves 8,578 triangles for other props.

| Skillet | Bowls | Triangles | Combined GLB bytes |
| --- | --- | ---: | ---: |
| Real-time | Real-time | 91,422 | 12,348,364 |
| Detail | Real-time | 135,002 | 13,658,024 |
| Real-time | Detail | 174,104 | 14,829,560 |
| Detail | Detail | 217,684 | 16,139,220 |

If the mixing bowls are in the background, start there when simplifying the scene. Switching the bowls to real-time saves 82,682 triangles, almost twice the saving from switching the skillet. The totals count one copy of each model and the extracted files before compression.

## Extract selected GLB models from the cookware ZIPs

The two editions use identical filenames. To combine them without overwriting a model, use the [offline planner](docs/edition-planner.html) and [extract.py](docs/extract.py) with Python 3.9 or newer. Download both files with GitHub’s **Download raw file** button.

1. Open the HTML file locally. Choose **Clear**, set the Dutch oven to **Detail** and the cast iron skillet to **Real-time**, then click **Save selection as JSON**.
2. Put the JSON, Python script and both original [v1.0.0 ZIPs](https://github.com/naurunnahansa/horrd-cookware/releases/tag/v1.0.0) in one folder. For a single edition you only need its ZIP.
3. In that folder run the following command. Use a new output folder each time.

```sh
python3 extract.py cookware-plan.json . kitchen
```

This example writes two GLBs totaling 10,885,212 bytes and 82,860 triangles, the CC0 notice and a record of each file’s edition. The script checks the archive hashes before writing any models. If you need an editable Blender project instead, open the [individual cookware listings](https://horrd.com/packs/cc0-cookware/).

## Run the Three.js example

With Node 22.13+ and npm, run these commands in a fresh terminal.

```sh
git clone https://github.com/naurunnahansa/horrd-cookware.git
cd horrd-cookware
npm ci
npm test
npm run dev
```

Open the local address shown by Vite. Select a piece, drag to orbit, scroll or pinch to zoom, and try the slider. The page loads Three.js and the chosen preview on demand. Preview GLBs in `public/previews/` use JPEG textures up to 512 pixels across, with the same mesh and moving parts. The download buttons and Blender example use the full textures in `public/models/`. To deploy a copy under a subdirectory, run `npm run build` and serve the resulting `dist/` folder.

| Model page | Size in mm (W × D × H) | Studio triangles | Studio GLB |
| --- | --- | ---: | ---: |
| [Dutch oven](https://horrd.com/asset/universal-home-361-collection9-cc0) | 333 × 260 × 155 | 21,542 | 4.2 MB |
| [Mixing bowls](https://horrd.com/asset/universal-home-371-collection9-cc0) | 304 × 260 × 123 | 59,866 | 6.6 MB |
| [Tagine](https://horrd.com/asset/universal-home-380-collection9-cc0) | 362 × 300 × 234 | 18,471 | 10.0 MB |

### Which GLB should I import into Blender?

On each of the three model pages above, **GLB** gives you the detailed mesh. Choose **Source ZIP** for the editable Blender scene (`scene.blend`) and the lighter mesh (`game.glb`). The three files in this repository’s `public/models/` match those lighter GLBs byte for byte.

| Prop | Standalone GLB triangles | ZIP · game.glb triangles | Download size reduction for the GLB alone |
| --- | ---: | ---: | ---: |
| Dutch oven | 51,304 | 21,542 | 18.7% |
| Mixing bowls | 142,548 | 59,866 | 27.2% |
| Tagine | 43,986 | 18,471 | 7.4% |

All three lighter meshes use about **58% fewer triangles**. Why does the tagine save only 7.4% in file size? Its six embedded images are unchanged. We compared the SHA-256 hashes of the image data in each pair. The oven and bowls also keep all three of their original images apiece. The percentages compare individual GLB files, excluding the rest of the ZIP.

For a scale check, import the [Dutch oven](https://horrd.com/asset/universal-home-361-collection9-cc0) into a metric Blender scene. Measure the closed pot across both handles, front to back and from base to knob. Expect roughly **333 × 260 × 155 mm** for the detailed model. When checking the editable scene, select just the pot and lid assemblies. The studio backdrop will throw off your measurement.

### Move a lid without separating its hardware

The Dutch oven groups its dome, bolt and knob under one parent. Three.js changes spaces in glTF node names to underscores. For example, `Lift lid` becomes `Lift_lid`. Save the closed height once and add the lift distance in metres.

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'

const { scene: oven } = await new GLTFLoader().loadAsync('./models/dutch-oven.glb')
const lid = oven.getObjectByName('Lift_lid')
const closed = lid.position.y

function setLid(fraction) {
  lid.position.y = closed + 0.11 * fraction
}
setLid(0.5) // raise the assembly 55 mm
```

[The viewer](src/viewer.js) also computes a bounding box, places the lowest vertex on the floor and frames the object without scaling it. [The lift helper](src/model-utils.js) accepts multiple travel distances for nested designs. Try changing the bowl offsets in [models.json](src/models.json).

### How far should a GLB lid lift before sliding sideways?

The stock pot needs about 17 mm of lift to leave a 10 mm gap above the highest fixed part. The tagine needs about 24 mm. Measuring from the visible rim can miss a raised handle or a recessed edge on the lid.

| CC0 model and editable source | GLB filename | Real-time lift | Detail lift |
| --- | --- | ---: | ---: |
| [Dutch oven](https://horrd.com/asset/universal-home-361-collection9-cc0) | `dutch-oven.glb` | 15.57 mm | 15.50 mm |
| [Stock pot](https://horrd.com/asset/universal-home-364-collection9-cc0) | `stock-pot.glb` | 16.80 mm | 16.80 mm |
| [Roaster](https://horrd.com/asset/universal-home-368-collection9-cc0) | `roaster.glb` | 16.40 mm | 16.40 mm |
| [Tagine](https://horrd.com/asset/universal-home-380-collection9-cc0) | `tagine.glb` | 23.98 mm | 23.96 mm |

These are rounded values for the v1.0.0 ZIPs. The [Three.js helper](src/lid-clearance.js) uses unrounded vertex bounds. It measures the two groups once, so a slider can update the position without scanning the geometry on every frame.

To try this in the Vite project, copy `models/stock-pot.glb` from either ZIP into `public/models/`. Use this code in a module inside `src/` with your existing Three.js scene. Call `planLid` once before placing the pot.

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { planLid } from './lid-clearance.js'

const { scene: pot } = await new GLTFLoader().loadAsync('./models/stock-pot.glb')
const { lid, travelMm, setLift } = planLid(pot, 'stock-pot', 10)
scene.add(pot)
const closedX = lid.position.x
setLift(1)
lid.position.x = closedX + 0.35
console.log(travelMm.toFixed(2)) // 16.80
```

To close it, restore `lid.position.x = closedX` before calling `setLift(0)`. The gap assumes the original scale and an upright lift. The calculation only checks the pot itself. Leave room for nearby shelves and other props.

## Rebuild the Blender still life

Start from the repository root with Blender 5.3 on your path. Choose unused output filenames. The script starts in a separate background process, imports only the bundled example meshes and builds the set and lights with Blender primitives.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python studio/still_life.py -- \
  --blend kitchen.blend --out kitchen.png --width 1920 --samples 64
```

On macOS you can replace `blender` with `/Applications/Blender.app/Contents/MacOS/Blender`. Use `--width 960 --samples 8` for a quick preview. Open the resulting file to adjust the materials, sunlight and camera. To edit only one piece, import its GLB via **File → Import → glTF 2.0**.

## Render the full set

Download one of the two ZIPs above into the repository root and leave it zipped. This [Blender script](studio/contact_sheet.py) checks the release digest before importing the 20 GLBs. It uses a single orthographic camera, three area lights and two dark side panels to give stainless steel a visible edge.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python studio/contact_sheet.py -- horrd-cookware-realtime.zip cookware.jpg
```

Use a fresh output filename. Add `--proof` at the end for a 600 × 400 test. For a closer look at the geometry, run the same command with `horrd-cookware-detail.zip` and a different output name. The downloaded GLBs retain their original scale.

## Verification and license

The 40 release files passed the Khronos glTF Validator with no errors or warnings and were imported in Blender 5.3.1. Five copies needed corrections to zero-length tangent vectors. Their manifests record each correction and the original digest. No positions or triangle counts changed.

Horrd produced the models with an AI-assisted workflow. The [20-model cookware pack](https://horrd.com/packs/cc0-cookware/) uses CC0 1.0. You can use the models in personal and commercial projects without attribution. The [full pack notice](docs/COOKWARE-CC0.txt) matches the root `LICENSE.txt` in all three downloads. The [three-model viewer sample](public/ASSETS.txt) has its own CC0 notice.

To verify a download, compare its SHA-256 with the [real-time and detail checksums](https://github.com/naurunnahansa/horrd-cookware/releases/download/v1.0.0/SHA256SUMS.txt) or the [Blender library checksum](https://github.com/naurunnahansa/horrd-cookware/releases/download/v1.1.0/SHA256SUMS.txt). Then read the notice without opening a 3D file. For example, on macOS run

```sh
shasum -a 256 horrd-cookware-realtime.zip
unzip -p horrd-cookware-realtime.zip LICENSE.txt
```

The example code is [MIT licensed](LICENSE). Three.js retains its [own license](public/THREE-LICENSE.txt). The public asset search API has [separate usage limits](https://horrd.com/developers/). The examples here use local files.
