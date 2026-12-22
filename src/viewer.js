import * as THREE from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { OrbitControls } from 'three/addons/controls/OrbitControls.js'
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js'
import { makeLift } from './model-utils.js'

export function createViewer(viewport) {
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false })
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.75))
  renderer.toneMapping = THREE.ACESFilmicToneMapping
  renderer.toneMappingExposure = 1.08
  renderer.shadowMap.enabled = true
  renderer.shadowMap.type = THREE.PCFShadowMap
  const canvas = renderer.domElement
  canvas.hidden = true
  canvas.setAttribute('role', 'img')
  viewport.append(canvas)
  const scene = new THREE.Scene()
  scene.background = new THREE.Color(0xeae6dc)
  const room = new RoomEnvironment()
  const pmrem = new THREE.PMREMGenerator(renderer)
  const environment = pmrem.fromScene(room, 0.04)
  scene.environment = environment.texture
  scene.environmentIntensity = 0.82
  room.dispose()
  pmrem.dispose()
  const light = new THREE.DirectionalLight(0xffefdb, 2.35)
  light.position.set(-0.58, 1.1, 0.6)
  light.castShadow = true
  Object.assign(light.shadow.camera, { left: -0.45, right: 0.45, top: 0.45, bottom: -0.45, near: 0.1, far: 3 })
  light.shadow.camera.updateProjectionMatrix()
  light.shadow.mapSize.set(1024, 1024)
  light.shadow.normalBias = 0.00035
  light.shadow.bias = -0.00008
  light.shadow.radius = 3
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(4, 4), new THREE.ShadowMaterial({ opacity: 0.18 }))
  floor.rotation.x = -Math.PI / 2
  floor.receiveShadow = true
  scene.add(floor, light)
  const camera = new THREE.PerspectiveCamera(32, 1, 0.005, 6)
  const controls = new OrbitControls(camera, canvas)
  controls.enablePan = false
  controls.minDistance = 0.23
  controls.maxDistance = 1.75
  controls.maxPolarAngle = Math.PI / 2 - 0.035
  const loader = new GLTFLoader()
  let model, move, height, width, fraction, travel, generation = 0

  // Render only in response to input or a resize. The scene can sit idle
  // without burning frames or running a continuous animation loop.
  function draw() {
    if (!canvas.hidden && model) renderer.render(scene, camera)
  }
  function resize() {
    const { clientWidth: w, clientHeight: h } = viewport
    if (!w || !h) return
    renderer.setSize(w, h, false)
    camera.aspect = w / h
    camera.updateProjectionMatrix()
    draw()
  }
  const observer = new ResizeObserver(resize)
  observer.observe(viewport)
  controls.addEventListener('change', draw)

  function dispose(root) {
    const maps = new Set()
    root.traverse(child => {
      if (!child.isMesh) return
      child.geometry.dispose()
      for (const material of [child.material].flat()) {
        for (const entry of Object.values(material)) if (entry?.isTexture) maps.add(entry)
        material.dispose()
      }
    })
    for (const texture of maps) {
      texture.source?.data?.close?.()
      texture.dispose()
    }
  }
  function clear() {
    generation++
    canvas.hidden = true
    if (model) {
      scene.remove(model)
      dispose(model)
      model = move = undefined
    }
  }
  function frame(reset) {
    const total = height + fraction * travel
    const aim = new THREE.Vector3(0, total / 2 + 0.014, 0)
    const direction = reset ? new THREE.Vector3(0.21, 0.49, 1) : camera.position.clone().sub(controls.target)
    const distance = Math.max((width * 1.30) / camera.aspect, total * 1.21 + width * 0.50) /
      (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)))
    controls.target.copy(aim)
    camera.position.copy(aim).addScaledVector(direction.normalize(), distance)
    controls.update()
    draw()
  }
  async function load(info, url, onProgress) {
    clear()
    const ticket = generation
    const { scene: group } = await loader.loadAsync(url, onProgress)
    if (ticket !== generation) {
      dispose(group)
      return false
    }
    const bounds = new THREE.Box3().setFromObject(group, true)
    const center = bounds.getCenter(new THREE.Vector3())
    const size = bounds.getSize(new THREE.Vector3())
    group.position.set(-center.x, -bounds.min.y, -center.z)
    group.traverse(child => {
      if (child.isMesh) child.castShadow = child.receiveShadow = true
    })
    model = group
    move = makeLift(model, info.parts)
    height = size.y
    width = Math.max(size.x, size.z)
    travel = Math.max(...Object.values(info.parts))
    fraction = 0
    scene.add(model)
    canvas.setAttribute('aria-label', info.title + ' in 3D. Drag to rotate and scroll to zoom.')
    canvas.hidden = false
    resize()
    frame(true)
    return true
  }
  function wireframe(value) {
    model?.traverse(child => {
      if (child.isMesh) for (const material of [child.material].flat()) material.wireframe = value
    })
    draw()
  }
  function lift(value) {
    fraction = value
    move(value)
    frame(false)
  }
  function reset() {
    fraction = 0
    move(0)
    wireframe(false)
    frame(true)
  }
  return { load, clear, wireframe, lift, reset }
}
