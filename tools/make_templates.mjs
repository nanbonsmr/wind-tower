// Makes 1:1 printable buttress templates (two A4 pages, SVG in millimetres) and a profile table.
// Same formula as buildTower() in web/index.html.  Run:  node tools/make_templates.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const H = 36, B = 24, c = 9, f = 1.2, pad = 5, flare = 2.2, braceLevels = 4;
const S2 = Math.SQRT2, rc = (c / 2) * S2, rBase = (B / 2 - pad / 2) * S2, pil = 1.6;
const flareTop = f + (H - f) * 0.8, curlStart = H - 6;
const rOuter = y => {
  const t = Math.min(1, Math.max(0, (y - f) / (flareTop - f)));
  let r = rc + pil + (rBase - rc - pil) * Math.pow(1 - t, flare);
  if (y > curlStart) { const u = (y - curlStart) / 6; r += 2.2 * u * u; }
  return r;
};
const coreTop = H - 3, ya = f + 2.5, yb = coreTop - 5;
const levels = [...Array(braceLevels + 1)].map((_, k) => ya + (yb - ya) * k / braceLevels).concat(coreTop - 0.8);

// ---- profile table (markdown)
let table = '| Height y (cm) | Buttress centre from axis r (cm) | Gap to core corner (cm) |\n|---|---|---|\n';
for (const y of [1.2, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 35.5])
  table += `| ${y} | ${rOuter(y).toFixed(2)} | ${(rOuter(y) - 0.8 - rc).toFixed(2)} |\n`;
fs.writeFileSync(path.join(root, 'docs', 'buttress_profile_table.md'),
  '# Buttress profile (measured along the diagonal, from the building axis)\n\n' +
  `Core corner is at r = ${rc.toFixed(2)} cm. The buttress strip is 1.6 cm wide (r ± 0.8 cm).\n` +
  `Tie / brace levels (cm): ${levels.map(l => l.toFixed(1)).join(', ')}\n\n` + table);

// ---- SVG pages (units: mm, 1:1)
function page(yFrom, yTo, label) {
  const W = 210, Hp = 297, mx = 25, my = 20;   // margins
  const toX = r => mx + r * 10, toY = y => Hp - my - (y - yFrom) * 10;
  const pts = [];
  for (let y = Math.max(yFrom, f - 0.4); y <= Math.min(yTo, H - 0.5) + 1e-9; y += 0.1) pts.push(y);
  const outer = pts.map(y => `${toX(rOuter(y) + 0.8).toFixed(2)},${toY(y).toFixed(2)}`);
  const inner = pts.slice().reverse().map(y => `${toX(rOuter(y) - 0.8).toFixed(2)},${toY(y).toFixed(2)}`);
  let s = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}mm" height="${Hp}mm" viewBox="0 0 ${W} ${Hp}" font-family="Arial" font-size="3.5">\n`;
  s += `<rect width="${W}" height="${Hp}" fill="white"/>\n`;
  s += `<text x="${mx}" y="10" font-size="5" font-weight="bold">Buttress template ${label} - cut 4 copies</text>\n`;
  s += `<text x="${mx}" y="15">Print at 100% (turn OFF "fit to page"). Heights ${yFrom}-${yTo} cm.</text>\n`;
  s += `<text x="${mx}" y="19.5">Check: the 50 mm scale bar at the bottom must measure exactly 50 mm.</text>\n`;
  // scale bar
  s += `<line x1="${W - mx - 50}" y1="${Hp - 8}" x2="${W - mx}" y2="${Hp - 8}" stroke="black" stroke-width="0.6"/><text x="${W - mx - 50}" y="${Hp - 10}">50 mm</text>\n`;
  // axis and core-corner reference lines
  s += `<line x1="${toX(0)}" y1="${toY(yFrom)}" x2="${toX(0)}" y2="${toY(yTo)}" stroke="#888" stroke-width="0.3"/><text x="${toX(0) + 1}" y="${toY(yTo) + 10}" fill="#555">building axis</text>\n`;
  s += `<line x1="${toX(rc)}" y1="${toY(yFrom)}" x2="${toX(rc)}" y2="${toY(Math.min(yTo, coreTop))}" stroke="#2a6fdb" stroke-width="0.3" stroke-dasharray="2,1.5"/><text x="${toX(rc) + 1}" y="${toY(yFrom) - 2}" fill="#2a6fdb">core corner</text>\n`;
  // height ticks every cm
  for (let y = Math.ceil(yFrom); y <= yTo; y++) {
    const yy = toY(y);
    s += `<line x1="${toX(0) - (y % 5 ? 2 : 4)}" y1="${yy}" x2="${toX(0)}" y2="${yy}" stroke="black" stroke-width="0.25"/>`;
    if (y % 5 === 0) s += `<text x="${toX(0) - 12}" y="${yy + 1.2}">${y} cm</text>`;
    s += '\n';
  }
  // tie levels
  for (const l of levels) if (l >= yFrom && l <= yTo) {
    s += `<line x1="${toX(rc - 0.4)}" y1="${toY(l)}" x2="${toX(rOuter(l))}" y2="${toY(l)}" stroke="#c0392b" stroke-width="0.3" stroke-dasharray="1.5,1"/>`;
    s += `<text x="${toX(rOuter(l) + 1.2)}" y="${toY(l) + 1.2}" fill="#c0392b">tie @ ${l.toFixed(1)} cm</text>\n`;
  }
  // overlap/alignment line
  const al = label === 'A (lower)' ? yTo : yFrom;
  s += `<line x1="${toX(0)}" y1="${toY(al)}" x2="${W - 5}" y2="${toY(al)}" stroke="#27ae60" stroke-width="0.4" stroke-dasharray="4,2"/><text x="${toX(1)}" y="${toY(al) + (label === 'A (lower)' ? 4.5 : -1.5)}" fill="#27ae60">ALIGN line (${al} cm) - overlap pages here</text>\n`;
  // buttress band
  s += `<polygon points="${outer.concat(inner).join(' ')}" fill="#f2f0ea" stroke="black" stroke-width="0.5"/>\n`;
  if (yFrom <= f) s += `<line x1="${toX(rBase - 2.5 * S2)}" y1="${toY(f)}" x2="${toX(rBase + 2.5 * S2)}" y2="${toY(f)}" stroke="#666" stroke-width="0.4"/><text x="${toX(rBase - 2.5 * S2)}" y="${toY(f) + 5}" fill="#555">top of corner pad (1.2 cm)</text>\n`;
  return s + '</svg>\n';
}
fs.writeFileSync(path.join(root, 'docs', 'buttress_template_A_lower.svg'), page(0, 20, 'A (lower)'));
fs.writeFileSync(path.join(root, 'docs', 'buttress_template_B_upper.svg'), page(18, 37, 'B (upper)'));
console.log('wrote docs/buttress_template_A_lower.svg, docs/buttress_template_B_upper.svg, docs/buttress_profile_table.md');
console.log(table);
