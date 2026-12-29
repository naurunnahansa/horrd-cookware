# Horrd Cookware for Blender

This library contains 20 collection assets built from the high-detail GLBs. The models use metres. All textures are packed. Created with AI assistance and tested in Blender 5.3.1. No add-on, account or external script is needed.

## Browse online in Blender 5.3

The [remote library preview](https://github.com/naurunnahansa/horrd-cookware/releases/tag/remote-1.0.0-beta.1) lets you check the cookware before downloading the scene. Use this option or the offline ZIP. Installing both shows the same 20 models twice.

1. With internet access enabled, open [Asset Libraries in Preferences](https://docs.blender.org/manual/en/5.3/editors/preferences/asset_libraries.html). Add an online library and give it a name such as **Horrd Cookware**.
2. Paste the URL below into the library URL field, including the last slash.
3. Open the Asset Browser, select that library and look for **Dutch oven** in **Pots and pans**. Drag the collection into the scene. For a scale check, its width is about 333 mm.

```text
https://github.com/naurunnahansa/horrd-cookware/releases/download/remote-1.0.0-beta.1/
```

**Download size.** The catalog and all previews total about 279 KB. The first import fetches one 95.2 MB file containing all 20 collections. Further imports can use the cached file. If you need just a single prop, the [Horrd cookware collection](https://horrd.com/packs/cc0-cookware/) has individual model pages and GLB options.

GitHub hosts the index, previews and scene. We checked the public files against their SHA-256 hashes and read the index with Blender’s 5.3 parser. We still need to verify online importing in the desktop interface. For the tested local workflow, use the [offline ZIP](https://github.com/naurunnahansa/horrd-cookware/releases/tag/v1.1.0).

## Use one item

1. Extract the ZIP into a new folder. Keep the catalog file beside Horrd Cookware.blend.
2. In Blender, open Edit → Preferences → File Paths → Asset Libraries. Add the extracted folder.
3. Open the Asset Browser in your scene. Select the new library and drag in a collection. The three catalogs group pots and pans, bakeware, and preparation tools.
4. To edit individual mesh parts, use File → Append, open Horrd Cookware.blend, then Collection, and select the item you want.

Open Horrd Cookware.blend directly to see the full display. The example includes a camera, light and ground plane. Press F12 to render it.

The models retain their detail mesh geometry. For the original Blender projects, see the individual source links at https://horrd.com/packs/cc0-cookware/. The SHA-256 values in cookware.json refer to the input GLBs. Dimensions are width × depth × height in millimetres.

CC0 1.0 Universal. Credit is optional. See LICENSE.txt.
