import { Box3, Matrix4, PropertyBinding } from 'three'
import { makeLift } from './model-utils.js'

const lids = new Map([
  ['dutch-oven', 'Lift lid'],
  ['stock-pot', 'Lift off lid'],
  ['roaster', 'Roaster | lift lid'],
  ['tagine', 'Lift cover']
])

// Call once on a freshly loaded GLTFLoader scene at its original transform.
// Measure the entire stationary group, including handles above the rim.
export function planLid(scene, slug, gapMm = 10) {
  const raw = lids.get(slug)
  if (!raw) throw new Error('Unknown covered model: ' + slug)
  if (!Number.isFinite(gapMm) || gapMm < 0) throw new RangeError('Expected a nonnegative gap in mm')
  scene.updateWorldMatrix(true, true)
  if (!scene.matrixWorld.equals(new Matrix4())) {
    throw new Error('Plan the lift before placing or scaling the scene')
  }
  const name = PropertyBinding.sanitizeNodeName(raw)
  const lid = scene.getObjectByName(name)
  const vessel = scene.children.find(child => child !== lid)
  if (scene.children.length !== 2 || lid?.parent !== scene || !vessel) {
    throw new Error('Expected separate lid and vessel groups for ' + slug)
  }
  const top = new Box3().setFromObject(lid, true)
  const bottom = new Box3().setFromObject(vessel, true)
  if (top.isEmpty() || bottom.isEmpty()) throw new Error('Missing cookware geometry')
  const travel = Math.max(0, bottom.max.y - top.min.y + gapMm / 1000)
  return { lid, vessel, travelMm: travel * 1000, setLift: makeLift(scene, { [name]: travel }) }
}
