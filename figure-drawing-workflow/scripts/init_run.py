"""Initialize a run; create directories/config only, never generated figures."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path

import sys
from workflow_common import save_json


def relative(path, base):
    try:
        return Path(os.path.relpath(path, base)).as_posix()
    except ValueError:
        return str(path)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--paper', required=True, help='Existing manuscript/draft file')
    parser.add_argument('--paper-id', required=True)
    parser.add_argument('--library', required=True, help='Existing framework library directory')
    parser.add_argument('--run-dir', required=True)
    parser.add_argument('--width-pt', required=True, type=float)
    parser.add_argument('--height-pt', required=True, type=float)
    parser.add_argument('--font', default='Arial')
    parser.add_argument('--paper-width-mm', type=float, help='Verified final insertion width. Omit for an unverified trial.')
    parser.add_argument('--min-font-pt', type=float, default=5.0, help='Final minimum, within 5–8 pt')
    parser.add_argument('--max-font-pt', type=float, default=8.0, help='Final maximum, within 5–8 pt')
    args = parser.parse_args(argv)
    try:
        import math
        dimensions = [args.width_pt, args.height_pt]
        if args.paper_width_mm is not None:
            dimensions.append(args.paper_width_mm)
        if not all(math.isfinite(x) and x > 0 for x in dimensions):
            raise ValueError('Canvas and supplied insertion width must be positive and finite')
        if not 5 <= args.min_font_pt <= args.max_font_pt <= 8:
            raise ValueError('Final font limits must satisfy 5 <= minimum <= maximum <= 8 pt')
        if not args.paper_id.strip() or not args.font.strip():
            raise ValueError('paper-id and font must be nonempty')
        paper = Path(args.paper).expanduser().resolve()
        library = Path(args.library).expanduser().resolve()
        run_dir = Path(args.run_dir).expanduser().resolve()
        if not paper.is_file():
            raise ValueError('Paper does not exist: ' + str(paper))
        if not library.is_dir():
            raise ValueError('Library is not a directory: ' + str(library))
        run_path = run_dir / 'run.json'
        if run_path.exists() or (run_dir / 'design.md').exists():
            raise ValueError('Refusing to overwrite an existing run.json or design.md')
        template_path = Path(__file__).resolve().parents[1] / 'templates' / 'run.template.json'
        run = json.loads(template_path.read_text(encoding='utf-8-sig'))
        for directory in ('source', 'panels', 'reviews', 'final'):
            (run_dir / directory).mkdir(parents=True, exist_ok=True)
        for panel_id in ('a', 'b', 'c', 'd'):
            (run_dir / 'panels' / panel_id).mkdir(parents=True, exist_ok=True)
        run['paper'] = {'id': args.paper_id.strip(), 'draft': str(paper), 'supplements': []}
        run['library_path'] = relative(library, run_dir)
        run['output_dir'] = '.'
        run['design_path'] = 'design.md'
        run['current_version'] = 'v1'
        run['stage'] = 'understanding'
        run['canvas'] = {'width_pt': args.width_pt, 'height_pt': args.height_pt,
                         'paper_width_mm': args.paper_width_mm, 'expected_slides': 1}
        run['style']['font_family'] = args.font
        run['style']['min_font_pt'] = args.min_font_pt
        run['style']['max_font_pt'] = args.max_font_pt
        for artifact in run['panels'] + [run['final']]:
            artifact['version'] = 'v1'
        design = '''# Figure design

Paper: {paper_id}
Draft: {draft}
Current version: v1

## Framework Selection Analysis

### Core message

Read the whole paper first, including limitations and exceptions. Before opening the gallery, identify competing claims in six passes as specified in workflow.md#contribution-selection. Keep the motivation reference, the replaced component and the measured baseline distinct. Use the selected ID to refer to its drawing.contributions entry instead of repeating it here.

| Candidate and paper locator | Reference, condition, object, position, visible limitation and consequence | Distinguishing change, operation, receiver and direct effect | Evidence, owner, scope, counterexample, cost and unsupported inference | Keep, merge, weaken or remove and why |
| --- | --- | --- | --- | --- |
| | | | | |

Record competing alternatives only. Give the lead, necessary points, background and exclusions. Check relevance and evidence, necessity, nearest substitution with the name hidden, independent information, centrality and limited space in that order. A measurement gap or missing capability may take the place of a failed method. Identify demonstrated links and motivations separately.

Complete each line after the dash. Use the first line for one natural sentence about the condition, limitation, change and supported effect. Ask one concrete question. Map changes to recipients, roles, shared graphics, predicted misreadings and remedies. Locate evidence for the problem, change and benefit separately with conditions to keep on the figure. Include the strongest unchosen story and trade-off or explain why none competes.

- Core Contribution —
- Main Visual Question —
- Required Visual Relationships —
- Required Evidence —
- Selection rationale —

Before any framework choice run contribution_policy.py --stage selection with --run. Leave all choice fields empty until then. Later changes to the paper or selected claims require reassessment.

### Framework choice

Only now open the current guide and index. Register the paths. Update the rows for the actual families. Compare all active families and use real trial exports at insertion width for a close call. Identify which paper relation each family would weaken and which ordinary object risks taking over.

| Candidate | First focus, problem site, change and correspondence | Advantage, evidence and limitations | Reading cost, weakened links and distractions | Specific benefit and cost vs closest alternative, decision |
| --- | --- | --- | --- | --- |
| A_system_overview | | | | |
| B_method_comparison | | | | |
| C_problem_solution | | | | |
| D_capability_expansion | | | | |

Write the selected line as category / variant — specific reason. Record why the closest alternative loses, trial links if needed, reading order, relative space, adaptations and any local borrowing. Map work IDs to real regions and shared objects. Run contribution_policy.py --stage framework with --run before opening local templates.

- Selected Framework —
- Closest Alternative —
- Layout Adaptation —
- Panel Mapping —

## Panel plan

Plan the graphics before the wording. Use one row per actual relationship. Work IDs a–d track problem, method or measurement, scope and results. They prescribe neither the number of visible regions nor a local title, label or takeaway line.

| Work ID, main region and contribution ID | Scientific content, role (problem, change, benefit, condition, evidence or background) and source | Reader judgment and visual emphasis | Visible objects, relationships, receiver and before/after states | Likely misreading and visual remedy | Essential title, phrase or definition, if any, and what the graphic alone cannot tell |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

Examples only, never default drawing content. Two units share one visible, editable “(a) Selection” title. In the second use title=null, parent_title="(a) Selection", labels=[] and submodules={{}}. In placement/grouping identify the three retained shapes entering the receiver and the rest left among candidates. The output itself carries the takeaway, so omit the local heading, Filter, spare funnel and bottom row. Illustrative counts are not measurements. For real comparable ratios 1× / 2× / 4×, one nearby “Peak memory vs. A” with A = 1× may be essential. Omit the repeat if the axis already defines both metric and reference. Use the actual quantity and denominator.

## Mandatory drawing decisions

- Text. Fill drawing.text_plan for every work ID. Record role, source, placement, grouping, explanation and takeaway as intent. For paired routes record reference_limit and proposed_advantage with real scope and limitations. Show the difference through objects and aligned outputs. No compulsory positive/negative text. Test deletion, graphic replacement, sharing once and the shortest necessary definition even below 25%. Compare the reflowed export. Record disputed wording, misreading, visual alternative and final reason together for like cases.
- Type sizes. Treat the BitComm v2 role sizes as source examples. Set style.font_sizes_pt from the verified insertion width in canvas.paper_width_mm and all group scales. Require 5–8 pt inclusive for every visible label, respecting any narrower style limits. Unknown width means trial only. Inspect the rendered export at that width. Reflow before reducing any label.
- Titles and borders. Keep only the panel marker and title at each heading. Leave borders and corners free of floating model names, configurations and secondary notes. Put secondary shared settings in the paper caption. Never move, shrink or repackage those notes elsewhere in the figure. Keep direct object and operation labels only when essential. Preserve the metric, unit, direction, denominator, reference, legend and distinguishing conditions needed to read the data.
- Visual groups. Reuse real contours for independent routes or scenes. Hide each inner frame. If membership, order, sharing, input and output stay clear, remove it and its padding. Recheck paths. No separator rules. Omit redundant outcomes, including empty *_outcome groups. A necessary phrase may occur on one side only or once at the shared parent.
- Short captions. One editable numbered caption per independent visual region. Explicit title may be null when parent_title identifies that caption. For actual local titles set parent_title to null. labels is required and may be []. Child titles may be null. Register only actual visible words. Omit drawing.icons[].label if meaning is already clear. Do not fill empty rows or add invisible words.
- Icon-led layout. Use semantic objects, states, relationships and real evidence. For a findings paper, identify the actual measurement objects and steps without inventing an intervention. Keep simple identifiers small. Open up the actual mechanism or show the measured phenomenon. Resolve ambiguity with graphics and shared definitions before using a nearby editable name. Do not count decorative marks as information.
- Compactness. Use h = visible height of an ordinary one-line object label at print size. For each module and parent, distinguish functional space from recoverable gaps. Check label proximity, adjacent icons, gutters, connector lengths and detours, and all four outer margins on the whole export. Preserve data scales and necessary separation. Check the full export at 1 mm (17.5%) and 2 mm (5%), and every main region at 1 mm (20%). No local label? Use the same version’s full figure. If none, use a separately rendered reference string at the planned face, weight, size and scale. Record text, height, source and render, never add a probe to the figure. Measure across gaps, not along them.
- Paper-size sketch. Mark padding, gutters, alignment, entry and exit points, any reserved return paths, and room for actual captions and only necessary takeaways. Keep shared items outside individual routes. Retain meaningful axes, braces, leaders and data flows. Only for an actual separate outcome, use matched native group names such as b_left_enclosure and b_left_outcome for measurements.
- For each distinct group, complete a row below. A shared input or legend belongs to its common parent. Refer to manuscript locations already recorded above.

| Panel / group | Members, icon roles and nearby labels | Peer or parent | Entry, exit and line purpose | Frame, takeaway, functional and recoverable gaps | Source |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

- Export check. Inspect the actual panel and assembled slide at print width. Record object names, misplaced members, edge gaps and takeaway alignment. Review every candidate in manual_checks plus any missed dividers. Withhold this plan and all candidate lists until the independent reader has returned the image-only responses.
- Readability. Collect the independent image-only retelling before disclosing the caption, draft or design. Preserve the first response, then image-only follow-ups on visual substitution, boundaries, space and readability. Then send only the paper and necessary supplements. Save the independent claim before disclosing the design, choices and remaining context. Compare it with the paper and revise any missing, ambiguous or redundant writing. Verify a new export with a fresh reader after changes.
- Method. Show concrete operations, icons, objects and directed relations without formulas, including embedded artwork. Keep equations in the manuscript.
- Icons. Search the supplied library first. Record the meaning, object name, source, license and any fallback in run.drawing.icons.
- Performance in d and its final region. Select four or five independent, comparable conditions with paired methods. Record locations, metric and mark names in run.drawing.performance.groups. Keep actual numbers in the single plotting data source. Report missing comparisons in shortfall and block Performance and final acceptance.
- Before adding results, lock the pre-expansion PPTX or selected layout after comparison with freeze_performance.py. Keep the width, height and area within the original allocation. Check at print size and record any adjustments to legends, ticks, marks and spacing.
- Review. Record each must-fix, updated version, new render and actual independent reinspection. No approval is implied by this plan.

## Layout comparison

Compare the complete figure for a new paper, framework change, full redesign or multi-region reflow. For minor edits compare only the affected area. Identify any reused exports and why they still match. Match insertion width, height limit and printed type sizes by role. Record these values, the label used for h, common content, evidence and data footprint. For a new d reserve the true footprint before freezing, then test chart variants with real data inside the frozen area.

| Version and scope | Native PPTX and actual PNG viewed | Printed height and region sizes | Icon scale, detail and routing | Gaps between objects and groups, four margins | Readability, losses and reason | First focus, largest ordinary object and hardest change | Same claim, evidence scope, conditions and counterexamples retained or lost |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Standard Layout | | | | | | | |
| Compact Layout | | | | | | | |

Which export better locates each problem, distinguishes the change, links the change to the real effect and keeps exceptions visible? Show where recovered space helped each. If both fail, reflow and inspect again. Compare salience at the same paper width before using height as a deciding factor.

Inspect every area in Standard at the target width. Consolidate repeated causes. Revisit each significant issue in Compact, preserving the same facts, difficult examples, exceptions and printed type sizes. The visual encoding and amount of text may change. Verify equivalent reading. If Standard is already compact, show the actual trade-off. A changed icon does not close unrelated issues.

| Area and actual object | Waste, largest gap, cumulative padding, connector or oversized icon and impact | Missing mechanism, smallest detail or crowding | Replaceable words, repeated headings, removable frames | Trial and space recovered, its use or why kept | Reading before/after, remaining impact and decision |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

For disputed words record the original, loss when hidden, visual trial, sharing opportunity and final wording or removal. After deletion, resizing or unframing reclaim rows, columns, margins and containers. Reconnect ports and check title cutouts at print width. Record untriggered trials with reasons. “Optimized” alone is insufficient.

Chosen version and trade-offs — protect claims and readability first. Record the real structural change, reclaimed space and its use. Link any shrink or reflow trials and the corresponding review observations. Reopen the selected export at paper size. Neither trial pages nor diagnostic overlays belong in the deliverable.

## Reading at insertion size

For each current panel and again for the assembled figure, fill contribution_checks in the actual evidence file. Record the first focus and one-sentence recall (focus), the change visible with names and generic praise hidden (without_name), paths from each problem to recipients and evidence and back from benefits to conditions (trace), and the observed loss or recovery after deletion and reflow (remove_restore). Record unresolved must IDs, repair stage, new export, independent retest and version match. Reference the real records here. Do not prefill a verdict.

## Numbers and claims

Extract directly from the draft and supplements. For each number/claim used, record its exact manuscript location here or in the relevant caption/review. No experiment JSON/CSV is required. Resolve missing values with the author; do not invent data.

### Performance decisions by evidence question

Use these lines inside this design for each independent claim. Keep values in the plotting source and refer to its keys here. Do not copy example data. Include isolated gains, thresholds and local diagnostics. Declare applicable a/b/c IDs in drawing.performance.local_panels. The d comparison keeps the existing groups and frozen bounds.

1. Scope and question. Working panel and library role, reader's question, core claim, counterexample, direct metric, paper width basis, available height and fixed region width × height and area. Separate verified dimensions from provisional trials.
2. Evidence. Manuscript page, figure, table cell or log key, method, baseline, dataset/split, backbone, hardware, budget, workload, protocol, fixed vs varied factors. Raw or estimated value, unit, direction, denominator, sample unit, repeats, interval, aggregation, missing/failed/tied/regressed cases. Show formula, reference and unrounded inputs for each derived label.
3. Candidates. For each real option record intent, ID, required fields, visual channels and limitations. Compare at least three distinct forms when supported. Record rejected forms and missing fields if fewer. List actual library-relative guide, example SVG, working SVG, real first-page and main experiment images, crops and analyses opened, including omissions, what to borrow and what must change.
4. Trials. Record each native PPTX, exported PNG and paper-size reading for two or three candidates, or justify the only valid one. Match real data, legend, labels, units, bounds and font budget. Record extremes and exceptions, legibility, group count, use of space, excluded variants, chosen IDs and rationale, eligibility order and 7:3 result where applicable. Note content kept in the paper.
5. Build and self-check. Bind mark names and recomputation to source keys. Check original-to-chart and chart-to-original, limits, clipping, grayscale and editing. Record source and final size range, factor chain, visible text area union and method at panel and assembled scales. Link the current export and the main agent's section of the review report.
6. Review and handoff. Trace image-only response, source check, error location, responsible stage, revision and actual re-review in the existing report. Retain user confirmation per affected version. Record remaining impact in run.unresolved_issues and recheck the final slide, caption and source dependencies.

## Final deliverable\n\nOne native editable PPTX with exactly one slide containing the complete (a)-(d) teaser. Working panel files remain in panels/. Final path: final/<version>/<PaperID>_Figure1_Teaser_<version>.pptx; export the whole-figure PNG from this file.\n\n## Current decisions and open questions\n\n__PENDING__: Agree scientific content and layout; draw/review/confirm each panel; then assemble all panels onto the same final slide and review the complete file.\n'''.format(paper_id=args.paper_id.strip(), draft=run['paper']['draft'])
        (run_dir / 'design.md').write_text(design, encoding='utf-8')
        save_json(run_path, run)
        print(json.dumps({'status': 'initialized', 'run': str(run_path), 'artifacts_generated': False}, ensure_ascii=False))
        return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(json.dumps({'status': 'fail', 'error': str(exc)}, ensure_ascii=False))
        return 2


if __name__ == '__main__':
    sys.exit(main())
