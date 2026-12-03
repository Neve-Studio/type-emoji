// Service code for Emoji Kit: loading pieces (sample kits, zip, folder, one layer),
// the layer panel, the buttons, and recolouring. Students do not need to touch this file.
// It talks to sketch.js through its globals: layers, kit, combo, selected,
// nameOf(), nextPiece(), randomize(), drawEmoji(), PAPER, savePNG(), saveGrid().

const BOARD = 1000; // SVGs are rasterised at this size, the board of the README convention
// Kits made before free layers had these five folders without numbers: they keep this order.
const LEGACY = ['faccia', 'occhi', 'sopracciglia', 'bocca', 'accessori'];
let order = {}; // layer name -> the number in front of its folder (Infinity = none: alphabetical, on top)
const $ = (id) => document.getElementById(id);

function setStatus(text, isError = false) {
  $('status').textContent = text;
  $('status').classList.toggle('error', isError);
}

// '1-carrozzeria', '01_carrozzeria', '1 carrozzeria' -> [1, 'carrozzeria']; 'ruote' -> [Infinity, 'ruote'].
function splitPrefix(folder) {
  const m = folder.trim().match(/^(\d+)[-_ .]+(.+)$/);
  return m ? [Number(m[1]), m[2].toLowerCase()] : [Infinity, folder.trim().toLowerCase()];
}

// The sample kits come as data (kits/*/kit.js), so they also load from file://. They are
// loaded only when asked for (the menu, ?demo or ?kit=): the students' copy has no kits/.
// key '' starts from an empty kit.
async function loadSampleKit(key = $('sampleKit').value) {
  kit = {};
  combo = {};
  order = {};
  layers = [];
  selected = 0;
  if (!key) {
    updatePanel();
    return setStatus('Nessun kit: carica i tuoi livelli da «Carica i tuoi pezzi».');
  }
  if (!window.SAMPLE_KITS?.[key]) {
    await new Promise((done) => document.head.append(Object.assign(document.createElement('script'), { src: `kits/${key}/kit.js`, onload: done, onerror: done })));
  }
  const sample = window.SAMPLE_KITS?.[key];
  if (!sample) {
    updatePanel();
    return setStatus(`Questa copia non ha il kit di esempio: manca kits/${key}/kit.js.`, true);
  }
  const files = [];
  for (const [layer, pieces] of Object.entries(sample.pieces)) {
    for (const p of pieces) files.push({ path: `${layer}/${p.name}.svg`, blob: async () => new Blob([p.svg]) });
  }
  await useFiles(files, `kit di esempio «${sample.label}»`);
}

// files: [{ path: '2-occhi/tondi.svg', blob: async () => Blob }]. The layer is the first folder
// of the path (inside a single root folder, if there is one), or oneLayer for loose files.
// A loaded layer replaces the one with the same name; the others stay.
async function useFiles(files, label, oneLayer) {
  const found = [];
  for (const f of files) {
    const dirs = f.path.split('/');
    const file = dirs.pop();
    if (!/\.(svg|png)$/i.test(file) || file.startsWith('.') || dirs.some((d) => d.toLowerCase() === '__macosx')) continue;
    found.push({ ...f, file, dirs });
  }
  // A zip of the kit folder, or the kit folder itself: its layers are one level down.
  const root = found[0]?.dirs[0];
  if (!oneLayer && found.every((f) => f.dirs[0] === root) && found.some((f) => f.dirs.length > 1)) {
    found.forEach((f) => f.dirs.shift());
  }
  const groups = {};
  for (const f of found) {
    const folder = oneLayer ?? f.dirs[0];
    if (!folder) continue; // a loose file next to the layer folders
    const [num, layer] = splitPrefix(folder);
    (groups[layer] ||= { num, files: [] }).files.push(f);
  }
  const names = Object.keys(groups);
  if (!names.length) {
    return setStatus(`${label}: non ho trovato ${oneLayer ? 'file .svg o .png' : 'cartelle con file .svg o .png'}.`, true);
  }
  const legacy = names.every((n) => LEGACY.includes(n) && groups[n].num === Infinity);
  const skipped = [];
  const placed = []; // layers that are new or came with another number: they go to the place of their number
  for (const layer of names) {
    const pieces = [];
    for (const f of groups[layer].files) {
      try {
        pieces.push({ name: f.file.replace(/\.\w+$/, ''), img: await toImage(await f.blob(), f.file) });
      } catch (err) {
        skipped.push(f.file);
      }
    }
    if (!pieces.length) continue;
    kit[layer] = pieces.sort((a, b) => a.name.localeCompare(b.name, 'it', { numeric: true }));
    combo[layer] = 0;
    const num = groups[layer].num;
    const before = order[layer];
    // Without a number, a reloaded layer keeps its place.
    order[layer] = num !== Infinity ? num : order[layer] ?? (legacy ? LEGACY.indexOf(layer) + 1 : Infinity);
    if (!layers.includes(layer) || order[layer] !== before) placed.push(layer);
  }
  // The others stay where they are, also after a move with ▲ ▼: each placed layer goes in
  // before the first one that sorts after it. On a kit in number order this is the plain sort.
  const sorts = (a, b) => order[a] - order[b] || a.localeCompare(b, 'it', { numeric: true });
  layers = layers.filter((l) => !placed.includes(l));
  for (const layer of placed.sort(sorts)) {
    const at = layers.findIndex((l) => sorts(l, layer) > 0);
    layers.splice(at < 0 ? layers.length : at, 0, layer);
  }
  selected = Math.min(selected, Math.max(layers.length - 1, 0));
  updatePanel();
  const counts = layers.map((l) => `${l} ${kit[l].length}`).join(' · ');
  setStatus(`Caricato: ${label}. Livelli: ${counts}.` + (skipped.length ? ` Non letti: ${skipped.join(', ')}.` : ''), skipped.length > 0);
}

// A Blob of an SVG or PNG becomes a p5.Image. SVGs exported without width and height
// (Illustrator's "responsive") would rasterise at 300x150: give them the board size first.
async function toImage(blob, file) {
  let source;
  if (/\.svg$/i.test(file)) {
    const svg = new DOMParser().parseFromString(await blob.text(), 'image/svg+xml').documentElement;
    if (svg.nodeName !== 'svg') throw new Error(`${file} is not an SVG`);
    if (!svg.getAttribute('viewBox')) {
      svg.setAttribute('viewBox', `0 0 ${parseFloat(svg.getAttribute('width')) || BOARD} ${parseFloat(svg.getAttribute('height')) || BOARD}`);
    }
    const [, , w, h] = svg.getAttribute('viewBox').trim().split(/[\s,]+/).map(Number);
    svg.setAttribute('width', BOARD);
    svg.setAttribute('height', Math.round((BOARD * h) / w));
    source = new XMLSerializer().serializeToString(svg);
    blob = new Blob([source], { type: 'image/svg+xml' });
  } else {
    blob = new Blob([blob], { type: 'image/png' });
    source = await new Promise((done) => { const r = new FileReader(); r.onload = () => done(r.result); r.readAsDataURL(blob); });
  }
  const url = URL.createObjectURL(blob);
  try {
    const img = await loadImage(url);
    img.source = source; // the SVG text or the PNG data URI, for saveSVG()
    return img;
  } finally {
    URL.revokeObjectURL(url);
  }
}

// The emoji of now as one SVG on the 1000 x 1000 board, on PAPER like the PNG. drawEmoji runs on a
// hidden canvas whose image() only records which piece goes where, so the SVG gets the layer order,
// frame 0 of the ANIMAZIONI and the COLORI ink exactly as the PNG does.
function saveSVG() {
  const g = createGraphics(BOARD, BOARD);
  g.pixelDensity(1);
  const drawn = [];
  g.image = (img, x = 0, y = 0, w = img.width, h = img.height) =>
    drawn.push({ img, m: g.drawingContext.getTransform().translate(x, y).scale(w / BOARD, h / BOARD) });
  drawEmoji(g, combo, BOARD);
  g.remove();
  const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
  const defs = [];
  const body = [];
  drawn.forEach(({ img, m }, k) => {
    const layer = layers.find((l) => { const p = kit[l][combo[l]]; return p && (p.img === img || Object.values(p.img.inks || {}).includes(img)); });
    if (!layer) return; // not a piece of the kit
    const piece = kit[layer][combo[layer]];
    const ink = piece.img === img ? null : Object.keys(piece.img.inks).find((c) => piece.img.inks[c] === img);
    let attrs = `data-layer="${esc(layer)}" data-piece="${esc(piece.name)}"`;
    if (!m.isIdentity) attrs += ` transform="matrix(${[m.a, m.b, m.c, m.d, m.e, m.f].join(' ')})"`;
    if (ink) {
      // COLORI: the same flat colour as inked(), keeping the piece's transparency.
      defs.push(`<filter id="ink${k}" color-interpolation-filters="sRGB"><feFlood flood-color="${esc(ink)}"/><feComposite in2="SourceGraphic" operator="in"/></filter>`);
      attrs += ` filter="url(#ink${k})"`;
    }
    body.push(`<g ${attrs}>${/^data:/.test(piece.img.source)
      ? `<image width="${BOARD}" height="${BOARD}" preserveAspectRatio="none" href="${piece.img.source}"/>`
      : nestedSVG(piece.img.source, `p${k}-`)}</g>`);
  });
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${BOARD}" height="${BOARD}" viewBox="0 0 ${BOARD} ${BOARD}">
<defs>${defs.join('')}</defs>
<rect id="carta" width="${BOARD}" height="${BOARD}" fill="${esc(PAPER)}"/>
${body.join('\n')}
</svg>
`;
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([svg], { type: 'image/svg+xml' }));
  a.download = 'emoji.svg';
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

// A piece's SVG stretched over the whole board, as image(img, 0, 0, size, size) draws it.
// Its ids and classes get the prefix p: Illustrator gives every file the same .st0 and the
// same ids, and in one document a <style> applies to all the pieces.
// shortcut: renames only .class and #id in <style> and #id in attributes; enough for Illustrator, Figma, Inkscape exports.
function nestedSVG(text, p) {
  const svg = new DOMParser().parseFromString(text, 'image/svg+xml').documentElement;
  const all = [svg, ...svg.querySelectorAll('*')];
  const ids = new Set(all.map((e) => e.getAttribute('id')).filter(Boolean));
  const classes = new Set(all.flatMap((e) => (e.getAttribute('class') || '').split(/\s+/)).filter(Boolean));
  for (const e of all) {
    for (const a of [...e.attributes]) {
      if (a.name === 'id') a.value = p + a.value;
      else if (a.name === 'class') a.value = a.value.trim().split(/\s+/).map((c) => p + c).join(' ');
      else a.value = a.value.replace(/#([\w.:-]+)/g, (s, id) => (ids.has(id) ? `#${p}${id}` : s));
    }
  }
  for (const s of svg.querySelectorAll('style')) {
    s.textContent = s.textContent.replace(/([.#])(-?[_a-zA-Z][\w-]*)/g, (s, k, n) => ((k === '.' ? classes : ids).has(n) ? k + p + n : s));
  }
  for (const a of ['x', 'y']) svg.removeAttribute(a);
  svg.setAttribute('width', BOARD);
  svg.setAttribute('height', BOARD);
  svg.setAttribute('preserveAspectRatio', 'none');
  return new XMLSerializer().serializeToString(svg);
}

// A copy of the piece in one flat colour, keeping its transparency. Cached per colour.
function inked(img, color) {
  img.inks ||= {};
  if (!img.inks[color]) {
    const g = createGraphics(img.width, img.height);
    g.pixelDensity(1);
    g.image(img, 0, 0);
    g.drawingContext.globalCompositeOperation = 'source-in';
    g.noStroke();
    g.fill(color);
    g.rect(0, 0, img.width, img.height);
    img.inks[color] = g;
  }
  return img.inks[color];
}

// ▲ swaps layer i with the one drawn over it (dir = 1), ▼ with the one under it (dir = -1).
// The selection stays on the same layer.
function moveLayer(i, dir) {
  const j = i + dir;
  if (j < 0 || j >= layers.length) return;
  [layers[i], layers[j]] = [layers[j], layers[i]];
  if (selected === i) selected = j;
  else if (selected === j) selected = i;
  updatePanel();
}

// One row per layer, in drawing order (the first row is the bottom layer): arrow left,
// layer and piece name, piece number, arrow right, then ▲ ▼ to move the layer.
// Without a kit: the empty state on the board, and nothing to randomize or export.
function updatePanel() {
  const panel = $('panel');
  panel.innerHTML = layers.length ? '' : '<p class="muted">Nessun livello: carica un kit da «Carica i tuoi pezzi».</p>';
  $('empty').hidden = layers.length > 0;
  for (const id of ['random', 'png', 'svg', 'grid']) $(id).disabled = !layers.length;
  layers.forEach((layer, i) => {
    const row = document.createElement('div');
    row.className = 'row' + (i === selected ? ' selected' : '');
    row.dataset.layer = layer;
    row.innerHTML = `<button class="arrow">‹</button>
      <span class="label"><span class="layer"></span><span class="name"></span></span>
      <span class="count">${combo[layer] + 1}/${kit[layer].length}</span>
      <button class="arrow">›</button>
      <span class="move"><button class="up">▲</button><button class="down">▼</button></span>`;
    // Folder and file names go in as text, never as HTML.
    row.querySelector('.layer').textContent = layer;
    row.querySelector('.name').textContent = nameOf(layer) ?? 'nessuno';
    const [prev, next, up, down] = row.querySelectorAll('button');
    prev.setAttribute('aria-label', `${layer}: pezzo prima`);
    next.setAttribute('aria-label', `${layer}: pezzo dopo`);
    up.title = `${layer}: porta sopra`;
    down.title = `${layer}: porta sotto`;
    up.setAttribute('aria-label', up.title);
    down.setAttribute('aria-label', down.title);
    up.disabled = i === layers.length - 1;
    down.disabled = i === 0;
    prev.onclick = () => nextPiece(layer, -1);
    next.onclick = () => nextPiece(layer, 1);
    // Moving a layer does not select its row.
    up.onclick = (e) => { e.stopPropagation(); moveLayer(i, 1); };
    down.onclick = (e) => { e.stopPropagation(); moveLayer(i, -1); };
    row.onclick = () => { selected = i; updatePanel(); };
    panel.append(row);
  });
}

// Files from a folder picker keep their path in webkitRelativePath.
const fromInput = (input) => [...input.files].map((f) => ({ path: f.webkitRelativePath || f.name, blob: async () => f }));

window.addEventListener('DOMContentLoaded', () => {
  // ?demo preloads the faces, ?kit=auto-comic-sans a given sample kit: for projecting and demo links.
  const query = new URLSearchParams(location.search);
  const wanted = query.get('kit') ?? (query.has('demo') ? 'comic-sans' : '');
  if ([...$('sampleKit').options].some((o) => o.value === wanted)) $('sampleKit').value = wanted;
  // A clicked button keeps the focus, and then the space bar would click it again.
  document.addEventListener('click', (e) => e.target.closest('button')?.blur());
  $('random').onclick = () => randomize();
  $('png').onclick = () => savePNG();
  $('svg').onclick = () => saveSVG();
  $('grid').onclick = () => saveGrid();
  // Typing a layer name or choosing a kit with the keyboard must not move the pieces.
  for (const id of ['layerName', 'sampleKit']) $(id).addEventListener('keydown', (e) => e.stopPropagation());
  $('sampleKit').onchange = async (e) => {
    await loadSampleKit();
    randomize();
    e.target.blur(); // or the arrow keys would change the kit instead of the pieces
  };
  $('zipFile').onchange = async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    try {
      const zip = await JSZip.loadAsync(file);
      const files = Object.values(zip.files).filter((z) => !z.dir).map((z) => ({ path: z.name, blob: () => z.async('blob') }));
      await useFiles(files, file.name);
    } catch (err) {
      setStatus(`${file.name}: non riesco ad aprirlo come zip (${err.message}).`, true);
    }
    e.target.value = '';
  };
  $('folder').onchange = async (e) => {
    const files = fromInput(e.target);
    await useFiles(files, files[0]?.path.split('/')[0] ?? 'cartella');
    e.target.value = '';
  };
  $('layerFiles').onchange = async (e) => {
    const name = $('layerName').value.trim();
    if (!name) setStatus('Scrivi prima il nome del livello, per esempio 4-naso, poi scegli i file.', true);
    else await useFiles(fromInput(e.target), `${e.target.files.length} file nel livello ${name}`, name);
    e.target.value = '';
  };
});
