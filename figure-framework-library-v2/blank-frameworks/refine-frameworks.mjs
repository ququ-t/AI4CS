// Reproducible in-place edits of the source deck's existing native shapes.
// Use the bundled Node.js runtime. The source PPTX remains unchanged.
// Settings live in refinement-parameters.json; existing outputs are not overwritten.
import fs from 'node:fs/promises';
import path from 'node:path';
import { homedir } from 'node:os';
import { createHash } from 'node:crypto';
import { fileURLToPath, pathToFileURL } from 'node:url';

const outputDir = path.dirname(fileURLToPath(import.meta.url));
const workspaceDir = path.resolve(outputDir, '../..');
const buildDir = path.join(workspaceDir, '.codex-build', 'teaser-frameworks-refined-20261209');
const nodeModules = process.env.RUNTIME_NODE_MODULES || path.resolve(path.dirname(process.execPath), '../node_modules');
process.env.RUNTIME_NODE_MODULES = nodeModules;
const runtimePython = process.env.RUNTIME_PYTHON || path.resolve(path.dirname(process.execPath), '../../python/python.exe');
const skillRoot = path.join(homedir(), '.codex', 'plugins', 'cache', 'openai-primary-runtime', 'presentations');
async function findPresentationsSkill() {
  if (process.env.PRESENTATIONS_SKILL_DIR) return path.resolve(process.env.PRESENTATIONS_SKILL_DIR);
  const versions = await fs.readdir(skillRoot).catch(() => []);
  for (const version of versions.sort((a, b) => b.localeCompare(a, 'en', { numeric: true }))) {
    const dir = path.join(skillRoot, version, 'skills', 'presentations');
    const helper = path.join(dir, 'container_tools', 'artifact_tool_utils.mjs');
    if (await fs.access(helper).then(() => true, () => false)) return dir;
  }
  throw new Error('Set PRESENTATIONS_SKILL_DIR to the presentations skill directory containing container_tools/artifact_tool_utils.mjs.');
}
const skillDir = await findPresentationsSkill();
const { PresentationFile, FileBlob } = await import(pathToFileURL(path.join(nodeModules, '@oai/artifact-tool/dist/artifact_tool.mjs')).href);
const { finalizePresentation } = await import(pathToFileURL(path.join(skillDir, 'container_tools/artifact_tool_utils.mjs')).href);
const params = JSON.parse(await fs.readFile(path.join(outputDir, 'refinement-parameters.json'), 'utf8'));
const sourcePath = path.join(outputDir, params.source_file);
const finalPath = path.join(outputDir, params.output_file);
const previewDir = path.join(outputDir, params.preview_dir);
const digest = createHash('sha256').update(await fs.readFile(sourcePath)).digest('hex');
if (digest !== params.source_sha256) throw new Error('Source PPTX has changed; review the parameters before applying');
for (const file of [finalPath, ...params.previews.map(x => path.join(previewDir, x))]) {
  try { await fs.access(file); throw new Error('Refusing to overwrite: ' + file); }
  catch (error) { if (error.code !== 'ENOENT') throw error; }
}
await fs.mkdir(buildDir, {recursive:true});
await fs.mkdir(previewDir, {recursive:true});
const presentation = await PresentationFile.importPptx(await FileBlob.load(sourcePath));
if (presentation.slides.items.length !== 4) throw new Error('Expected four slides');
const positionOf = shape => ({left:shape.position.left,top:shape.position.top,width:shape.position.width,height:shape.position.height});
const snapshot = p => p.slides.items.map(slide => ({
  notes: slide.speakerNotes.text,
  shapes: slide.shapes.items.map(shape => ({
    name: shape.name, geometry: shape.geometry, position: positionOf(shape),
  })),
}));
const before = snapshot(presentation);
const expectedNames = [['A1','A2','A3','A4'],['B1','B2','B3'],['C1','C2','C3'],['D1','D2','D3','D4']];
for (let i=0; i<4; i++) {
  if (JSON.stringify(before[i].shapes.map(x=>x.name)) !== JSON.stringify(expectedNames[i])) throw new Error('Unexpected source shapes');
  // Render from the actual source deck before editing, for comparison.
  const png = await presentation.export({slide:presentation.slides.items[i],format:'png',scale:2});
  await fs.writeFile(path.join(buildDir, 'before-' + params.previews[i]), new Uint8Array(await png.arrayBuffer()));
}
for (const setting of params.adjustments) {
  const slide = presentation.slides.items[setting.slide-1];
  const byName = new Map(slide.shapes.items.map(shape => [shape.name, shape]));
  for (const name of setting.top_shapes) {
    const shape = byName.get(name);
    if (!shape || shape.geometry !== 'rect' || shape.position.height !== setting.top_height_before) throw new Error('Unexpected source rectangle: '+name);
    const old = positionOf(shape);
    shape.position = {...old, height:old.height + setting.divider_down_px};
  }
  const bottom = byName.get(setting.bottom_shape);
  const old = positionOf(bottom);
  if (old.top !== setting.bottom_top_before || old.height !== setting.bottom_height_before) throw new Error('Unexpected lower rectangle');
  bottom.position = {...old, top:old.top + setting.divider_down_px, height:old.height - setting.divider_down_px};
  const notes = String(slide.speakerNotes.text);
  const originalRatio = notes.split('\n').find(x=>x.startsWith('比例调整：'));
  if (!originalRatio) throw new Error('Source ratio note missing');
  const newRatio = setting.slide === 1
    ? '比例调整：保留 2:1 横画布和上排约 27:46:27 的宽度关系。优化版将 A1–A3 高度从 260 增至 324，A4 顶边从 324 下移至 388、高度从 436 调为 372；上下净高度约 47:53。上排增加方法和示例的填充空间，下方仍保留完整量化证据空间；外边距、24 的排间距及下缘不变。'
    : '比例调整：保留 2:1 横画布和两路线等宽。优化版将 B1/B2 高度从 308 增至 332，B3 顶边从 372 下移至 396、高度从 388 调为 364；上下净高度约 48:52。两方案同步获得更多机制展示空间，下方仍统一承接结果；外边距、24 的排间距及下缘不变。';
  slide.speakerNotes.text = notes.replace(originalRatio,newRatio);
}
const after = snapshot(presentation);
for (const index of params.unchanged_slides) {
  if (JSON.stringify(before[index-1]) !== JSON.stringify(after[index-1])) throw new Error('Unchanged slide modified: '+index);
}
for (let i=0; i<4; i++) {
  for (let j=0; j<before[i].shapes.length; j++) {
    const a=before[i].shapes[j],b=after[i].shapes[j];
    if(a.name!==b.name || a.geometry!==b.geometry || a.position.left!==b.position.left || a.position.width!==b.position.width) throw new Error('Unexpected horizontal change');
  }
}
const candidatePath = path.join(buildDir,'candidate.pptx');
await (await PresentationFile.exportPptx(presentation)).save(candidatePath);
await finalizePresentation({
  workspaceDir,candidatePath,finalPath,pythonExecutable:runtimePython,
  integrityValidatorPath:path.join(skillDir,'container_tools/inspect_presentation_package_integrity.py'),
  layoutValidatorPath:path.join(skillDir,'container_tools/inspect_presentation_layout_geometry.py'),
  explicitTotalSlideCount:4,requiredNativeTableOwnerSlides:[],requiredNativeChartOwnerSlides:[],
  layoutArgs:['--expected-slide-size-emu','15240000,7620000'],
  verifyArtifactToolImport:true,
  receiptPath:path.join(buildDir,'validation.json')
});
const saved = await PresentationFile.importPptx(await FileBlob.load(finalPath));
const savedSnapshot = snapshot(saved);
for(let i=0;i<4;i++) {
  if(JSON.stringify(after[i].shapes)!==JSON.stringify(savedSnapshot[i].shapes)) throw new Error('Saved geometry differs');
  const png = await saved.export({slide:saved.slides.items[i],format:'png',scale:2});
  await fs.writeFile(path.join(previewDir,params.previews[i]),new Uint8Array(await png.arrayBuffer()));
}
await fs.writeFile(path.join(buildDir,'object-comparison.json'),JSON.stringify({before,after,saved:savedSnapshot},null,2));
if(createHash('sha256').update(await fs.readFile(sourcePath)).digest('hex')!==digest) throw new Error('Source deck was modified');
console.log(JSON.stringify({pptx:finalPath,previews:previewDir,changes:params.adjustments},null,2));
