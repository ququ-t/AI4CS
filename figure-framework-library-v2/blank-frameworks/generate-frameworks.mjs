// Four editable blank teaser layouts. Run with the bundled Node.js runtime.
// Output names are fixed; existing files are not silently overwritten.
// Optional env: RUNTIME_NODE_MODULES, RUNTIME_PYTHON, PRESENTATIONS_SKILL_DIR.
import fs from 'node:fs/promises';
import path from 'node:path';
import { homedir } from 'node:os';
import { fileURLToPath, pathToFileURL } from 'node:url';

const outputDir = path.dirname(fileURLToPath(import.meta.url));
const workspaceDir = path.resolve(outputDir, '../..');
const buildDir = path.join(workspaceDir, '.codex-build', 'teaser-frameworks-20261209');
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
const { Presentation, PresentationFile, FileBlob } = await import(pathToFileURL(path.join(nodeModules, '@oai/artifact-tool/dist/artifact_tool.mjs')).href);
const { finalizePresentation } = await import(pathToFileURL(path.join(skillDir, 'container_tools/artifact_tool_utils.mjs')).href);
const finalPath = path.join(outputDir, 'teaser-frameworks.pptx');

export const canvas = { width: 1600, height: 800 };
const rect = (name, left, top, width, height) => ({ name, left, top, width, height });
export const layouts = [
  {
    category: 'A 系统总览型',
    preview: 'A_system_overview.png',
    reference: 'raw-teaser-figure/A_system_overview/2024_CVPR_EfficientSAM_fig1.png',
    rectangles: [
      rect('A1', 40, 40, 396, 260),
      rect('A2', 460, 40, 680, 260),
      rect('A3', 1164, 40, 396, 260),
      rect('A4', 40, 324, 1520, 436)
    ],
    notes: [
      '类别：A 系统总览型；主框架，4 个独立原生矩形。',
      'A1 输入与任务边界：代表性输入、任务目标与必要条件。',
      'A2 核心系统与依赖：解释输出形成的关键功能、协作关系及必要依赖。',
      'A3 输出与实际表现：与 A1 对应的输出、行为或应用效果。',
      'A4 整体能力与代价证据：支持核心系统主张的真实量化依据。成本和组件分析按实际主张加入。',
      '布局：上排 A1、A2、A3 从左到右，下方 A4 横跨三者。A4 评价整条系统关系，不是下一执行阶段。',
      '来源对齐：原图上方输入、中央成组处理、右侧输出分别抽象为 A1–A3，下方综合性能图整体并入 A4，不预拆内部模块或实验。',
      '比例调整：原图较接近方形，本页适配统一 2:1 横画布。上排框宽约 27:46:27，核心系统保留较大解释空间；上下净高度约 37:63，保留下方证据较大的主次。此为所选工作比例，并非原图逐像素描摹。'
    ]
  },
  {
    category: 'B 方案对照型',
    preview: 'B_method_comparison.png',
    reference: 'raw-teaser-figure/B_method_comparison/2025_ICCV_RSD_fig1.png',
    rectangles: [
      rect('B1', 40, 40, 748, 308),
      rect('B2', 812, 40, 748, 308),
      rect('B3', 40, 372, 1520, 388)
    ],
    notes: [
      '类别：B 方案对照型；主框架，3 个独立原生矩形。',
      'B1 参照路线及共同条件：可与本文路线对应的输入、关键机制与输出或目标。',
      'B2 本文路线及改动解释：与 B1 对应的机制变化、作用位置与设计目的。',
      'B3 统一比较证据：两条路线在可比条件下的真实量化比较。成本和机制验证仅按相关主张加入。',
      '布局：B1 与 B2 在上排等宽并列，下方 B3 横跨两条路线，属于两者的共同评价；方案间不是执行先后。',
      '来源对齐：原图上排左右两套结构对应 B1/B2，下方多个比较图统一合并为 B3。共享条件随路线入口说明，不新增顶栏、创新点框或内部实验小框。',
      '比例调整：原图纵向更充足，本页适配统一 2:1 横画布。两条路线宽度相同，保留可比较的展示条件；上下净高度约 44:56，继承下方证据略大的空间分配。'
    ]
  },
  {
    category: 'C 问题解决型',
    preview: 'C_problem_solution.png',
    reference: 'raw-teaser-figure/C_problem_solution/2024_CVPR_MLPLearner_fig1.png',
    rectangles: [
      rect('C1', 40, 40, 530, 720),
      rect('C2', 594, 40, 440, 720),
      rect('C3', 1058, 40, 502, 720)
    ],
    notes: [
      '类别：C 问题解决型；主框架，3 个独立原生矩形。',
      'C1 问题情境与诊断：问题发生条件、位置、可观察现象与影响。',
      'C2 洞察与针对性改造：针对问题的关键设计及可追踪的改动前后关系。',
      'C3 改善状态与验证边界：检验 C1 问题是否改善的真实量化依据，并对应 C2。改善状态与量化验证合并。',
      '布局：C1、C2、C3 从左到右构成诊断、设计、验证的论证推进，不表示一次执行流程。',
      '来源对齐：原图左侧诊断、中部改动前后结构、右侧效果与代价结果分别对应三个主框。C2 内的两结构不拆主框，C3 的多个指标不拆框，不新增输出或底部实验区域。',
      '比例调整：原图是较宽的横向三段，本页适配统一 2:1 工作画布，提高纵向可用空间。三框宽约 36:30:34，继承两侧诊断/证据略宽、中部设计略窄的分配。所有内部内容留待目标 draft 填充。'
    ]
  },
  {
    category: 'D 多场景／多能力展开型',
    preview: 'D_capability_expansion.png',
    reference: 'raw-teaser-figure/D_capability_expansion/2026_ICML_SpatioLM_fig1.png',
    rectangles: [
      rect('D1', 40, 40, 532, 500),
      rect('D2', 596, 40, 964, 238),
      rect('D3', 596, 302, 964, 238),
      rect('D4', 40, 564, 1520, 196)
    ],
    notes: [
      '类别：D 多场景／多能力展开型；主框架，4 个独立原生矩形。',
      'D1 共享基础与共同条件：可复用的关键功能及实际共享边界。',
      'D2 应用单元一：独立目标、输入、共享方法的作用、输出与本应用的证据。',
      'D3 应用单元二：与 D2 有实质区别的独立应用及其对应证据。',
      'D4 第三应用单元：第三个独立应用及其证据，适配、交互、行为序列或更多案例按需填入。',
      '布局：上半部分左列由 D1 独占，跨越右侧 D2、D3 的整体高度；D2 在右上，D3 在右下。D4 位于整个上半部分下方，横跨左右两列。',
      'D2、D3、D4 在逻辑上是同层级应用。D4 不是全图统一证据区，也不是前两个应用之后的执行步骤，各应用未来的局部证据均在各自区域内。',
      '来源对齐：原图左侧共享基础、右上和右中应用以及下方横跨应用对应 D1–D4。原图底部适配、案例、结果合并在 D4 内，不预画内部子区；局部适配不是通用必填条件。',
      '比例调整：保留参考的跨行跨列结构。上部左右净宽约 36:64，上下净高度约 72:28；D2/D3 等高。底区较宽以容纳需要较多说明空间的第三应用，后续信息量不足时按指南调整。本次固定保留已指定四框主版本。'
    ]
  }
];

await fs.mkdir(outputDir, { recursive: true });
await fs.mkdir(buildDir, { recursive: true });
for (const file of ['teaser-frameworks.pptx', ...layouts.map(x => x.preview)]) {
  try { await fs.access(path.join(outputDir, file)); throw new Error('Refusing to overwrite existing output: ' + file); }
  catch (error) { if (error.code !== 'ENOENT') throw error; }
}
const presentation = Presentation.create({ slideSize: canvas });
for (const layout of layouts) {
  const slide = presentation.slides.add();
  slide.background.fill = '#FFFFFF';
  for (const box of layout.rectangles) {
    const { name, ...position } = box;
    slide.shapes.add({
      name, geometry: 'rect', position, fill: 'none',
      line: { style: 'solid', fill: '#666666', width: 1.5 },
      shadow: 'shadow-none'
    });
  }
  slide.speakerNotes.text = [
    ...layout.notes,
    '指南：../framework-guide.md，“基于素材的空白框架定义”中的本类主框架及来源对齐。',
    '主要参考素材：' + path.basename(layout.reference),
    '参考相对路径：../' + layout.reference,
    '对象名称为 A1 等稳定编号，仅用于选择窗格和后续编辑；编号、用途及说明不在画布显示。',
    '统一样式：2:1 白色横向工作画布，无填充矩形、细灰边框。画布上仅有主要分区边界。',
    '参考图只提供空间组织，不移植其中的文字、模型、图表或数据；源内容复核问题继续以指南为准。'
  ].join('\n');
}
const candidatePath = path.join(buildDir, 'candidate.pptx');
await (await PresentationFile.exportPptx(presentation)).save(candidatePath);
await finalizePresentation({
  workspaceDir, candidatePath, finalPath,
  pythonExecutable: runtimePython,
  integrityValidatorPath: path.join(skillDir, 'container_tools/inspect_presentation_package_integrity.py'),
  layoutValidatorPath: path.join(skillDir, 'container_tools/inspect_presentation_layout_geometry.py'),
  explicitTotalSlideCount: 4,
  requiredNativeTableOwnerSlides: [],
  requiredNativeChartOwnerSlides: [],
  layoutArgs: ['--expected-slide-size-emu', '15240000,7620000'],
  verifyArtifactToolImport: true,
  receiptPath: path.join(buildDir, 'validation.json')
});

// Render from the saved final PPTX, so the previews use the delivered geometry.
const saved = await PresentationFile.importPptx(await FileBlob.load(finalPath));
if (saved.slides.items.length !== 4) throw new Error('Slide count changed during export');
for (let i = 0; i < layouts.length; i++) {
  const png = await saved.export({ slide: saved.slides.items[i], format: 'png', scale: 2 });
  await fs.writeFile(path.join(outputDir, layouts[i].preview), new Uint8Array(await png.arrayBuffer()));
}
console.log(JSON.stringify({ pptx: finalPath, previews: layouts.map(x => x.preview), rectangles: layouts.map(x => x.rectangles.map(r => r.name)), canvas }, null, 2));
