import { test } from 'node:test'
import assert from 'node:assert/strict'
import { Box3, BoxGeometry, Group, Mesh } from 'three'
import { planLid } from '../src/lid-clearance.js'

test('roaster clears the highest fixed part and returns to its original height', () => {
  const scene = new Group(), lid = new Group(), vessel = new Group()
  lid.name = 'Roaster_|_lift_lid'
  const handle = new Mesh(new BoxGeometry(.03, .04, .03))
  handle.position.y = .10
  vessel.add(handle, new Mesh(new BoxGeometry(.3, .18, .2)))
  lid.position.y = .12
  lid.add(new Mesh(new BoxGeometry(.25, .06, .15)))
  scene.add(vessel, lid)
  const { setLift, travelMm } = planLid(scene, 'roaster')
  assert.ok(Math.abs(travelMm - 40) < .001)
  setLift(1)
  const bounds = node => new Box3().setFromObject(node, true)
  assert.ok(Math.abs(bounds(lid).min.y - bounds(vessel).max.y - .01) < 1e-7)
  setLift(0)
  assert.equal(lid.position.y, .12)
  assert.throws(() => planLid(scene, 'roaster', -1), RangeError)
  assert.throws(() => planLid(scene, 'stock-pot'), /separate/)
  scene.scale.setScalar(2)
  assert.throws(() => planLid(scene, 'roaster'), /scaling/)
})
