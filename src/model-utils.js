// GLTFLoader replaces spaces in node names with underscores. Moving a parent
// keeps all of its child meshes together without editing the model geometry.
export function makeLift(scene, parts) {
  const controls = Object.entries(parts).map(([name, travel]) => {
    const node = scene.getObjectByName(name)
    if (!node) throw new Error('Missing movable node ' + name)
    return { node, travel, height: node.position.y }
  })
  return amount => {
    const fraction = Math.max(0, Math.min(1, amount))
    for (const { node, travel, height } of controls) node.position.y = height + fraction * travel
  }
}
