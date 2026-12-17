// Generates the printable / Blender files from the same geometry code used by web/index.html.
// Run from the project folder:   npm install   then   npm run export
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import * as THREE from 'three';
import { STLExporter } from 'three/addons/exporters/STLExporter.js';
import { GLTFExporter } from 'three/addons/exporters/GLTFExporter.js';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const outDir = path.join(root, 'export');
fs.mkdirSync(outDir, { recursive: true });

// --- pull buildTower() out of the web page so there is one source of truth
const html = fs.readFileSync(path.join(root, 'web', 'index.html'), 'utf8');
const m = html.match(/\/\/ === TOWER GEOMETRY START ===([\s\S]*?)\/\/ === TOWER GEOMETRY END ===/);
if (!m) throw new Error('Geometry markers not found in web/index.html');
const buildTower = new Function(m[1] + '\nreturn buildTower;')();

// --- GLTFExporter needs FileReader, which Node does not have
if (typeof globalThis.FileReader === 'undefined') {
  globalThis.FileReader = class {
    readAsArrayBuffer(blob) { blob.arrayBuffer().then(b => { this.result = b; this.onloadend && this.onloadend(); this.onload && this.onload({ target: this }); }); }
    readAsDataURL(blob) { blob.arrayBuffer().then(b => { this.result = `data:${blob.type || 'application/octet-stream'};base64,` + Buffer.from(b).toString('base64'); this.onloadend && this.onloadend(); this.onload && this.onload({ target: this }); }); }
  };
}

function wrapped(params, scale, zUp) {
  const g = buildTower(THREE, params);
  const w = new THREE.Group(); w.add(g); w.scale.setScalar(scale);
  if (zUp) w.rotation.x = Math.PI / 2;    // three.js is Y-up, slicers expect Z-up
  w.updateMatrixWorld(true);
  return w;
}

function signedVolume(geom) {
  const g = geom.index ? geom.toNonIndexed() : geom, p = g.attributes.position.array;
  let v = 0;
  for (let i = 0; i < p.length; i += 9)
    v += (p[i] * (p[i + 4] * p[i + 8] - p[i + 5] * p[i + 7]) - p[i + 1] * (p[i + 3] * p[i + 8] - p[i + 5] * p[i + 6]) + p[i + 2] * (p[i + 3] * p[i + 7] - p[i + 4] * p[i + 6])) / 6;
  return v;
}

const configs = [
  { file: 'full_design', params: {} },
  { file: 'no_bracing', params: { bracing: false, coreBracing: false } },
  { file: 'core_only', params: { buttresses: false, bracing: false, coreBracing: false } },
  { file: 'setback_spire', params: { design: 'setback', height: 48 } },
];

// sanity check: every closed part must have positive volume (outward-facing normals)
{
  const g = buildTower(THREE, {});
  let total = 0, bad = [];
  g.traverse(o => { if (o.isMesh) { const v = signedVolume(o.geometry); total += v; if (v <= 0) bad.push(o.name); } });
  const box = new THREE.Box3().setFromObject(g), size = box.getSize(new THREE.Vector3());
  console.log(`Model size (cm): ${size.x.toFixed(1)} x ${size.y.toFixed(1)} (tall) x ${size.z.toFixed(1)}`);
  console.log(`Sum of part volumes: ${total.toFixed(0)} cm^3 (overlapping parts counted twice)`);
  if (bad.length) { console.error('Inside-out parts:', bad); process.exit(1); }
}

const stl = new STLExporter();
for (const c of configs) {
  for (const pct of [100, 50]) {
    const data = stl.parse(wrapped(c.params, 10 * pct / 100, true), { binary: true });
    const name = `tower_${c.file}_${pct}pct_mm.stl`;
    fs.writeFileSync(path.join(outDir, name), Buffer.from(data.buffer));
    console.log('wrote export/' + name);
  }
}

const glb = await new Promise((res, rej) => new GLTFExporter().parse(wrapped({}, 0.01, false), res, rej, { binary: true }));
fs.writeFileSync(path.join(outDir, 'tower_full_design.glb'), Buffer.from(glb));
const glb2 = await new Promise((res, rej) => new GLTFExporter().parse(wrapped({ design: 'setback', height: 48 }, 0.01, false), res, rej, { binary: true }));
fs.writeFileSync(path.join(outDir, 'tower_setback_spire.glb'), Buffer.from(glb2));
console.log('wrote export/tower_setback_spire.glb');
console.log('wrote export/tower_full_design.glb (metres, Y-up glTF; Blender imports it Z-up automatically)');
