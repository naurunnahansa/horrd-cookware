# How much texture memory does a GLB need?

A smaller GLB can still load the same number of pixels. We compared both editions of [20 CC0 cookware models](https://horrd.com/packs/cc0-cookware/). For **17 of the 20 models**, switching to the real-time version left every embedded image at the same resolution.

## Check your own models offline

1. Open [texture-budget.html](texture-budget.html) on GitHub and use **Download raw file**.
2. Open the saved HTML file in a browser. Select one or more local GLBs. No server or account is needed.
3. Expand a filename to see the image sizes. Toggle mipmaps to compare a single image level with a complete chain. Selecting new files replaces the previous selection.

The calculator reads embedded PNG and JPEG images locally. A file with an unsupported image, such as KTX2 or an external URI, is excluded from the total. Check the included file count before comparing runs.

## A kitchen scene with a 224 MiB texture budget

Try the [offline edition planner](edition-planner.html). Download the raw HTML and open it locally. Start with **Mixed kitchen** and change the wok to **Detail** to see the texture estimate exceed 224 MiB. You can test the choices without downloading any models.

Suppose you want detailed silhouettes but have 224 MiB for these models’ textures. Keep the detailed geometry for 17 models and use the real-time versions of the three below. That leaves about 3.7 MiB in this estimate, so measure the scene on your target device before relying on that margin.

| Model | Detail with mipmaps | Real-time with mipmaps | Estimated saving |
| --- | ---: | ---: | ---: |
| [Wok](https://horrd.com/asset/universal-home-366-collection9-cc0) | 80 MiB | 32 MiB | 48 MiB |
| [Sheet pan](https://horrd.com/asset/universal-home-376-collection9-cc0) | 36 MiB | 16 MiB | 20 MiB |
| [Roaster](https://horrd.com/asset/universal-home-368-collection9-cc0) | 12 MiB | 5.33 MiB | 6.67 MiB |

The detailed wok has three 2048 × 2048 images and three 1024 × 1024 images. The real-time wok has six 1024 × 1024 images. The difference comes entirely from those three larger maps.

| Selection | Unpacked GLB files | RGBA8 base levels | RGBA8 with mipmaps |
| --- | ---: | ---: | ---: |
| All detail | 106.95 MiB | 221.25 MiB | 295.00 MiB |
| Three substitutions | 94.19 MiB | 165.25 MiB | 220.33 MiB |
| All real-time | 76.23 MiB | 165.25 MiB | 220.33 MiB |

If your priority is download size or triangle count, compare the [geometry and file sizes](choose-cookware.md) as well. The all-real-time selection saves another 17.96 MiB on disk compared with the mixed set.

## Can I get a GLB under 5 MB by reducing triangles?

Start with the bytes you plan to keep. For a limit of 5,000,000 bytes, subtract the embedded images first. The result has to cover mesh data, materials, scene descriptions, padding and the GLB headers.

We checked both editions of the [20 free CC0 cookware models](https://horrd.com/packs/cc0-cookware/). In **17 pairs**, the image payloads were byte-for-byte identical. The wok, roaster and sheet pan had different image payloads. Of the 20 real-time files, 14 fit the limit, three exceed it on images alone, and three leave some room but still exceed the limit.

| Real-time model | Embedded image bytes | Total GLB bytes | What to try |
| --- | ---: | ---: | --- |
| [Dutch oven](https://horrd.com/asset/universal-home-361-collection9-cc0) | 3,335,598 | 4,207,448 | Already fits with 792,552 bytes to spare. |
| [Sheet pan](https://horrd.com/asset/universal-home-376-collection9-cc0) | 4,256,420 | 5,023,796 | Look for a 23,796-byte saving in the export. Check the silhouette after any mesh edits. |
| [Tagine](https://horrd.com/asset/universal-home-380-collection9-cc0) | 9,209,605 | 9,985,604 | Resize or recompress images first. Keeping them all at this size rules out a 5 MB file. |

The other two models over the limit on images alone are the copper sauté pan and wok. The skillet and mixing bowls are in the same group as the sheet pan. A positive remainder only tells you how much space is available. It cannot predict whether your mesh will still look good after compression.

### Check your own file

Open the [GLB triangle and image byte counter](https://naurunnahansa.github.io/horrd-plugin/glb-counter/) and select one or two GLBs. It reads the declared image ranges locally. Equal image sizes alone cannot tell you whether the files contain identical images.

To compare the actual image data, save [image_budget.py](image_budget.py) and extract the two [v1.0.0 archives](https://github.com/naurunnahansa/horrd-cookware/releases/tag/v1.0.0) into folders named `detail` and `realtime`. Run this with Python 3.8 or later. Change the first number to test a different byte limit.

```sh
python3 image_budget.py 5000000 detail/models/tagine.glb realtime/models/tagine.glb
```

The script compares SHA-256 digests and lengths of the embedded images, ignoring order. Repeated references to one byte range count once. Duplicate copies stored in separate ranges count separately. It expects ordinary GLB 2.0 buffer views and rejects external image references, data URIs and partially overlapping images. These counts describe the unpacked GLB. Use the pixel estimates above for GPU memory planning.

## Reproduce the comparison

Extract both [v1.0.0 release archives](https://github.com/naurunnahansa/horrd-cookware/releases/tag/v1.0.0) into separate folders. Open each set of 20 GLBs together in the calculator. Each set contains 65 images. To check the mixed set, copy the detail folder and replace only `wok.glb`, `sheet-pan.glb` and `roaster.glb` with the corresponding real-time files. [Per-file measurements](texture-memory.csv) include exact byte counts.

We count each embedded image entry once at four bytes per pixel. At each mip level, halve both dimensions, round down and clamp each to at least one pixel. Sum through 1 × 1. One MiB is 1,048,576 bytes. We round the totals after summing.

These are estimates for uncompressed RGBA8 textures. A renderer may share images, allocate several textures per image, use GPU compression or skip mipmaps. Geometry, CPU copies, render targets and driver overhead are outside the estimate.
