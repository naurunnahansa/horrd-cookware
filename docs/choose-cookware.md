# Choosing CC0 cookware GLBs for a web scene

Suppose a kitchen scene has room for 60,000 more triangles and 10 MB of model files. You need a Dutch oven, a saucepan and a griddle, and the camera will pass close to the griddle. Which models fit?

| Selection | Triangles | GLB bytes |
| --- | ---: | ---: |
| All three in real-time quality | 45,873 | 7,778,944 |
| Real-time Dutch oven and steel saucepan, detail griddle | 57,815 | 8,155,528 |

The second choice puts the extra geometry where the viewer gets closest. Changing just the griddle adds 11,942 triangles and 376,584 bytes. A second copy of that griddle would push the scene past the triangle limit even if the browser reused the file.

[Download the two editions](../README.md#download-the-glb-editions) and extract them into separate folders. The filenames match. Copy `models/dutch-oven.glb` and `models/steel-saucepan.glb` from the real-time folder and `models/griddle.glb` from the detail folder. Keep the models at their original scale in metres.

## Compare the 20 models

Choose a name for the editable source. The numbers below refer to the [v1.0.0 release](https://github.com/naurunnahansa/horrd-cookware/releases/tag/v1.0.0). Each size is the individual GLB in decimal MB, rounded to two places. The [CSV](cookware.csv) gives exact byte counts and filenames.

| Model | Real-time triangles | Real-time MB | Detail triangles | Detail MB |
| --- | ---: | ---: | ---: | ---: |
| [Dutch oven](https://horrd.com/asset/universal-home-361-collection9-cc0) | 21,542 | 4.21 | 51,304 | 5.17 |
| [Cast iron skillet](https://horrd.com/asset/universal-home-362-collection9-cc0) | 31,556 | 5.71 | 75,136 | 7.02 |
| [Steel saucepan](https://horrd.com/asset/universal-home-363-collection9-cc0) | 15,685 | 2.00 | 37,362 | 2.69 |
| [Stock pot](https://horrd.com/asset/universal-home-364-collection9-cc0) | 25,951 | 2.92 | 61,824 | 4.11 |
| [Copper sauté pan](https://horrd.com/asset/universal-home-365-collection9-cc0) | 18,191 | 7.37 | 43,328 | 8.14 |
| [Wok](https://horrd.com/asset/universal-home-366-collection9-cc0) | 30,579 | 10.25 | 72,820 | 14.86 |
| [Griddle](https://horrd.com/asset/universal-home-367-collection9-cc0) | 8,646 | 1.57 | 20,588 | 1.95 |
| [Roaster](https://horrd.com/asset/universal-home-368-collection9-cc0) | 22,161 | 2.03 | 52,796 | 4.31 |
| [Steamer basket](https://horrd.com/asset/universal-home-369-collection9-cc0) | 42,413 | 3.99 | 101,152 | 5.68 |
| [Colander](https://horrd.com/asset/universal-home-370-collection9-cc0) | 45,742 | 3.05 | 108,936 | 4.55 |
| [Mixing bowl nest](https://horrd.com/asset/universal-home-371-collection9-cc0) | 59,866 | 6.64 | 142,548 | 9.12 |
| [Glass baking dish](https://horrd.com/asset/universal-home-372-collection9-cc0) | 23,948 | 1.00 | 57,020 | 2.06 |
| [Pie dish](https://horrd.com/asset/universal-home-373-collection9-cc0) | 39,828 | 4.27 | 94,836 | 5.93 |
| [Loaf tin](https://horrd.com/asset/universal-home-374-collection9-cc0) | 18,910 | 2.22 | 45,024 | 3.46 |
| [Muffin tray](https://horrd.com/asset/universal-home-375-collection9-cc0) | 29,934 | 2.41 | 71,272 | 3.60 |
| [Sheet pan](https://horrd.com/asset/universal-home-376-collection9-cc0) | 11,182 | 5.02 | 26,628 | 11.51 |
| [Cake tin](https://horrd.com/asset/universal-home-377-collection9-cc0) | 27,833 | 2.02 | 66,294 | 3.21 |
| [Cooling rack](https://horrd.com/asset/universal-home-378-collection9-cc0) | 16,387 | 1.59 | 32,092 | 1.97 |
| [Splatter guard](https://horrd.com/asset/universal-home-379-collection9-cc0) | 18,923 | 1.68 | 29,216 | 2.02 |
| [Tagine](https://horrd.com/asset/universal-home-380-collection9-cc0) | 18,471 | 9.99 | 43,986 | 10.78 |

## When bandwidth is the limit

Compare the real-time sheet pan and colander. The sheet pan has about a quarter of the triangles, yet its file is nearly 2 MB larger. Sort the CSV by bytes when deciding what to load first. For a scene with repeated props, count a shared file once for transfer and each visible copy for geometry. The [scene budget calculator](https://horrd.com/guides/game-asset-budget/) lets you try different quantities.

## How the measurements were checked

The two release ZIPs contain 40 GLBs. Each file was checked against its manifest hash and byte count. Triangle counts come from the default scene, summing each triangle primitive’s index count divided by three for every mesh instance. For unindexed primitives, use the position count instead. These figures describe stored geometry and file size. Frame rate, texture memory and network compression depend on the application and device.
