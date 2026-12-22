import models from './models.json'

const get = id => document.getElementById(id)
const viewport = get('viewport')
const wire = get('wire')
const lift = get('lift')
const save = get('save')
const source = get('source')
const list = get('list')
const original = [save.href, save.textContent, source.href, source.textContent, get('size').textContent, get('status').textContent]
const url = (info, ext) => './models/' + info.slug + '.' + ext
const megabytes = bytes => (bytes / 1e6).toFixed(1) + ' MB'
let viewer
let request = 0

function resetInterface() {
  lift.value = '0'
  wire.setAttribute('aria-pressed', 'false')
}
function close() {
  request++
  viewer?.clear()
  resetInterface()
  get('poster').hidden = false
  get('tools').hidden = get('adjust').hidden = true
  viewport.classList.remove('active')
  for (const button of list.children) button.setAttribute('aria-pressed', 'false')
  save.removeAttribute('download')
  ;[save.href, save.textContent, source.href, source.textContent, get('size').textContent, get('status').textContent] = original
}
async function choose(info, button) {
  close()
  const ticket = request
  button.setAttribute('aria-pressed', 'true')
  save.href = url(info, 'glb')
  save.download = info.slug + '.glb'
  save.textContent = 'Download GLB · ' + megabytes(info.bytes)
  source.href = info.source
  source.textContent = 'Editable Blender source ↗'
  get('size').textContent = info.dimensions.map(Math.round).join(' × ') + ' mm · W × D × H'
  get('status').textContent = 'Loading ' + info.title.toLowerCase() + '…'
  try {
    // No model or WebGL runtime is requested until someone selects a piece.
    const { createViewer } = await import('./viewer.js')
    if (ticket !== request) return
    viewer ??= createViewer(viewport)
    viewport.classList.add('active')
    const showProgress = event => {
      if (ticket !== request || !event.lengthComputable) return
      const percent = Math.round(100 * event.loaded / event.total)
      get('status').textContent = 'Loading ' + info.title.toLowerCase() + ' · ' + percent + '%'
    }
    const preview = './previews/' + info.slug + '.glb'
    if (!await viewer.load(info, preview, showProgress) || ticket !== request) return
    get('poster').hidden = true
    get('tools').hidden = get('adjust').hidden = false
    get('status').textContent = 'Drag to turn · Scroll or pinch to zoom'
    get('part').textContent = info.control
  } catch (err) {
    if (ticket !== request) return
    viewer?.clear()
    viewport.classList.remove('active')
    get('status').textContent = '3D preview unavailable. You can still download the GLB.'
    console.warn('Could not display the model', err)
  }
}
list.replaceChildren()
for (const model of models) {
  const button = document.createElement('button')
  const image = new Image()
  image.alt = ''
  image.src = url(model, 'webp')
  const text = document.createElement('span')
  const title = document.createElement('b')
  const facts = document.createElement('span')
  title.textContent = model.title
  facts.textContent = model.triangles.toLocaleString('en-US') + ' tris · ' + megabytes(model.previewBytes) + ' preview'
  text.append(title, facts)
  button.append(image, text)
  button.setAttribute('aria-pressed', 'false')
  button.addEventListener('click', () => choose(model, button))
  list.append(button)
}
get('close').onclick = close
get('reset').onclick = () => { resetInterface(); viewer.reset() }
wire.onclick = () => {
  const value = wire.getAttribute('aria-pressed') !== 'true'
  wire.setAttribute('aria-pressed', String(value))
  viewer.wireframe(value)
}
lift.oninput = () => viewer.lift(Number(lift.value) / 100)
