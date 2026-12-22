import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'
import { Object3D, PropertyBinding } from 'three'
import models from '../src/models.json' with { type: 'json' }
import { makeLift } from '../src/model-utils.js'

for (const info of models) {
  test(info.title + ' is self-contained and matches its source metadata', () => {
    const data = readFileSync('public/models/' + info.slug + '.glb')
    assert.equal(data.subarray(0, 4).toString(), 'glTF')
    assert.equal(data.readUInt32LE(4), 2)
    assert.equal(data.readUInt32LE(8), info.bytes)
    assert.equal(createHash('sha256').update(data).digest('hex'), info.sha256)
    const gltf = JSON.parse(data.toString('utf8', 20, 20 + data.readUInt32LE(12)))
    for (const entry of [...gltf.buffers, ...gltf.images]) assert.equal(entry.uri, undefined)
    let count = 0
    const scene = new Object3D()
    for (const node of gltf.nodes) {
      const part = new Object3D()
      part.name = PropertyBinding.sanitizeNodeName(node.name)
      part.position.y = node.translation?.[1] ?? 0
      scene.add(part)
      if (node.mesh != null) for (const primitive of gltf.meshes[node.mesh].primitives) {
        assert.equal(primitive.mode ?? 4, 4)
        count += gltf.accessors[primitive.indices].count / 3
      }
    }
    assert.equal(count, info.triangles)
    const heights = scene.children.map(n => n.position.y)
    const lift = makeLift(scene, info.parts)
    for (const fraction of [0.5, 1, 1, 0.3, 0]) {
      lift(fraction)
      scene.children.forEach((n, i) => {
        assert.equal(n.position.y, heights[i] + fraction * (info.parts[n.name] || 0))
      })
    }
  })
}
