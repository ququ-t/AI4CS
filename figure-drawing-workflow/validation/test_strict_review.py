"""Offline counterexamples. No historical file, user approval or review is edited.

Synthetic shapes, stripe masks and simulated receipts only. No real figure is
approved or represented by these tests. Run with python -B validation/test_strict_review.py.
"""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from PIL import Image
if __package__:
    from .test_drawing_policy import write_pptx, rewrite, WIDTH, HEIGHT, EMU, ROOT
else:
    from test_drawing_policy import write_pptx, rewrite, WIDTH, HEIGHT, EMU, ROOT

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from check_figure import Checker
from strict_review import (check_contribution_evidence, check_evidence, compare_trials, gap_checks, inventory, label_checks,
                           measure_gap, prose_reasons, review_checks, unresolved_history, _trial, validate_h)
from text_policy import check_contribution_review
from workflow_common import inspect_pptx, sha256


class TestStrict(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root/'figure.pptx'
        write_pptx(self.source)
        self.info = inspect_pptx(self.source)
        self.labels = {name: dict(role='label', target=name[0]+'_input' if name[0]=='a' else
                                 {'b':'b_icon', 'c':'c_scope', 'd':'d_axis'}[name[0]],
                                 loss='Object identity ' + obj['text'])
                       for name, obj in inventory(self.info).items()}
        self.images = {}
        for name, n in [('standard', 30), ('compact', 15), ('current', 16)]:
            path = self.root/(name+'.png')
            stripes = Image.new('L', (WIDTH, HEIGHT), 255)
            for y in (50, 51+n):
                stripes.paste(0, (0, y, WIDTH, y+1))
            stripes.save(path)
            self.images[name] = path
        self.region = dict(at='b:node to label', effect='The port is now closer to its operation.',
                           **{key:[0,0,1,1] for key in self.images})
        self.data = dict(author='/root', labels=self.labels, gaps=[self.region])
        self.meta = dict(scope='b', reviewer_agent_id='/root/reader',
                         blind_read=dict(reader_id='/root/reader (first response)',
                                         first_response='The node now has one visible input.'),
                         evidence_sha256='current', verdict=dict(
                             text='The skip label identifies the outgoing branch.',
                             spacing='The smaller top gap keeps the port clear of the title.', issues=[]))

    def test_long_sentences_and_shared_settings_anywhere(self):
        for label in ['Same question and article, no reasoning tokens',
                      'Place KV between the receiver prefix and the query',
                      'IDs and KV use matched selection policies',
                      'Gold is Cambridge', '10 draws per model', '同一标签换行\n未变短']:
            self.assertTrue(prose_reasons(label, 'title'), label)
        for label in ['(c) Three-way QA accuracy (%) ↑', 'Llama 8B', '−2.15', 'DC-UQ++', '?', '！']:
            self.assertFalse(prose_reasons(label, 'title'), label)

    def test_actual_text_binding_cannot_hide_extra_prose(self):
        self.assertFalse(label_checks(self.info, self.data))
        write_pptx(self.source, extra_shapes=[('b_note', 316, 92, 80, 12, 'No reasoning tokens')])
        info = inspect_pptx(self.source)
        self.assertTrue(label_checks(info, self.data))
        self.labels['b_note'] = dict(role='axis', target='b_icon', loss='Shares a protocol')
        self.assertTrue(label_checks(info, self.data))
        self.labels['b_note']['exception'] = dict(kind='name', source='Table 2', reason='technical name')
        self.assertTrue(label_checks(info, self.data))

    def test_actual_comparison_condition_needs_independent_definition_check(self):
        rewrite(self.source, 'Source context', 'Budget: 32')
        row = self.labels['a_label']
        row.update(role='condition', text='Budget: 32')
        info = inspect_pptx(self.source)
        self.assertTrue(label_checks(info, self.data))
        row['exception'] = dict(kind='definition', source='Table 4, second row',
                                reason='Otherwise the two input budgets would look identical.')
        self.assertFalse(label_checks(info, self.data))
        self.assertTrue(review_checks(self.data, self.meta, 'current', ''))
        self.meta['verdict']['exceptions'] = {'a_label': 'The rows differ only by the input budget.'}
        self.assertFalse(review_checks(self.data, self.meta, 'current', ''))

    def test_target_and_deletion_checks(self):
        self.labels['b_read']['target'] = 'missing'
        self.assertTrue(label_checks(self.info, self.data))
        for row in self.labels.values():
            row.update(target='a_input', loss='one stock sentence')
        self.assertTrue(label_checks(self.info, self.data))

    def test_no_native_labels_still_requires_visible_artwork(self):
        write_pptx(self.source, aid='a', omit='a_label')
        info = inspect_pptx(self.source)
        self.assertEqual({}, inventory(info))
        self.assertFalse(label_checks(info, {'labels': {}}))
        with self.assertRaises(ValueError):
            label_checks(info, {'labels': []})
        self.assertTrue(label_checks(info, self.data))
        for field in ('hidden', 'graphic_invisible'):
            obj = dict(info['objects'][0], **{field: True})
            self.assertTrue(label_checks({'objects': [obj]}, {'labels': {}}), field)
        self.assertTrue(label_checks({'objects': []}, {'labels': {}}))

    def test_definition_length_is_reviewed_and_wording_is_bound(self):
        phrase = 'Peak memory relative to method A'
        rewrite(self.source, 'Source context', phrase)
        info = inspect_pptx(self.source)
        row = self.labels['a_label']
        row.update(role='metric', text=phrase)
        self.assertTrue(prose_reasons(phrase, row['role']))
        self.assertFalse(label_checks(info, self.data))
        row['text'] = 'Source context'
        self.assertTrue(label_checks(info, self.data))

    def test_ticks_can_share_a_deletion_reason_without_losing_inventory_binding(self):
        ticks = [('d_tick_'+str(i), 280+30*i, 255, 15, 12, str(10*i)) for i in range(3)]
        write_pptx(self.source, aid='d', omit='d_title', extra_shapes=ticks)
        info = inspect_pptx(self.source)
        rows = {name: dict(text=obj['text'], role='axis', target='d_axis',
                           loss='Without the scale, bar lengths cannot be read as absolute counts.')
                for name, obj in inventory(info).items()}
        self.assertFalse(label_checks(info, {'labels': rows}))
        del rows['d_tick_1']
        self.assertTrue(label_checks(info, {'labels': rows}))

    def test_deleting_a_label_requires_reflow_but_not_a_fixed_height_reduction(self):
        write_pptx(self.source, aid='a')
        before = inspect_pptx(self.source)
        write_pptx(self.source, aid='a', omit='a_label')
        with self.assertRaises(ValueError):
            compare_trials(before, inspect_pptx(self.source))
        rewrite(self.source, f'x="{30*EMU}"', f'x="{20*EMU}"')
        changed = compare_trials(before, inspect_pptx(self.source))
        self.assertEqual(['a_label'], changed['before_only'])
        self.assertEqual([], changed['after_only'])
        self.assertEqual(0, changed['height_delta_pt'])
        write_pptx(self.source, aid='a', extra_shapes=[('a_result', 110, 30, 15, 15)])
        rewrite(self.source, 'Source context', 'Selected items')
        renamed = compare_trials(before, inspect_pptx(self.source))
        self.assertEqual(['a_label'], renamed['before_only'])
        self.assertEqual(['a_label'], renamed['after_only'])
        rewrite(self.source, 'Selected items', 'Source context')
        rewrite(self.source, 'sz="700"', 'sz="600"')
        with self.assertRaisesRegex(ValueError, 'retained anchor'):
            compare_trials(before, inspect_pptx(self.source))

    def test_visual_gap_needs_a_specific_reason_and_no_dummy_measurement(self):
        row = dict(at='b:diagonal branch', axis='visual',
                   effect='The closer turn still clears the input port.',
                   reason='The slanted branch has no bounded row or column.')
        errors, measures = gap_checks([row], 'b', self.images, WIDTH/10, 1.)
        self.assertFalse(errors)
        self.assertTrue(measures[0]['manual_review'])
        self.assertNotIn('mm', measures[0])
        self.assertNotIn('current_h', measures[0])
        for changed in [dict(reason=None), dict(effect='布局已优化'), dict(at='b:'),
                        dict(reason=row['effect']), dict(current=[0,0,0,0])]:
            self.assertTrue(gap_checks([dict(row, **changed)], 'b', self.images, WIDTH/10, 1.)[0])
        scopes = [dict(row, at=scope+':diagonal branch') for scope in ('a','b','c','d','layout')]
        self.assertTrue(gap_checks(scopes[:-1], 'final', self.images, WIDTH/10, 1.)[0])
        self.assertFalse(gap_checks(scopes, 'final', self.images, WIDTH/10, 1.)[0])

    def test_narrow_vertical_band_is_measured_across_the_gap(self):
        for path in self.images.values():
            image = Image.new('L', (WIDTH, HEIGHT), 255)
            for x in (100, 106):
                image.paste(0, (x, 10, x+1, 110))
            image.save(path)
        errors, findings = gap_checks([dict(self.region, axis='x')], 'b', self.images, WIDTH/10, 1.)
        self.assertFalse(errors)
        self.assertEqual(.5, findings[0]['current_h'])
        self.assertFalse(findings[0]['requires_reason'])

    def test_prepare_and_check_graphic_only_evidence_with_isolated_height_sample(self):
        # Simulated receipts and masks exercise binding only, never visual or renderer approval.
        def pair(name, omit, box):
            folder = self.root/name
            folder.mkdir()
            pptx, png = folder/'test.pptx', folder/'test.png'
            write_pptx(pptx, aid='a', omit=omit)
            if name == 'sample':
                rewrite(pptx, 'Source context', 'Hg')
                rewrite(pptx, 'sz="700"', 'sz="700" b="0"')
            elif name == 'compact':
                rewrite(pptx, f'x="{30*EMU}"', f'x="{20*EMU}"')
            mask = Image.new('L', (4*WIDTH, 4*HEIGHT), 255)
            mask.paste(0, box)
            mask.save(png)
            receipt = dict(schema_version=1, version='v1', renderer=dict(name='simulated', version='unit test'),
                           input=dict(path=str(pptx), sha256=sha256(pptx)),
                           canvas=dict(width_pt=WIDTH, height_pt=HEIGHT, slide_count=1),
                           exports=[dict(path=str(png), sha256=sha256(png), slide=1,
                                         width_px=mask.width, height_px=mask.height)])
            (folder/'render_receipt.json').write_text(json.dumps(receipt), encoding='utf-8')
            return str(pptx), str(png)

        standard = pair('standard', None, (120,120,200,208))
        compact = pair('compact', 'a_label', (80,120,160,208))
        sample = pair('sample', 'a_input', (222,130,256,150))
        run_path = self.root/'run.json'
        width_mm = 154
        artifact = dict(id='a', version='v1', pptx_path=compact[0])
        run = dict(panels=[artifact], canvas=dict(paper_width_mm=width_mm),
                   style=dict(font_sizes_pt=dict(label=7)))
        run_path.write_text(json.dumps(run), encoding='utf-8')
        subprocess.run([sys.executable, '-B', str(ROOT/'scripts/prepare_evidence.py'),
                        '--run', str(run_path), '--artifact', 'a', '--author', 'synthetic',
                        '--standard', *standard, '--compact', *compact, '--h-sample', *sample],
                       check=True, capture_output=True)
        path = self.root/'reviews/a-v1.evidence.json'
        data = json.loads(path.read_text(encoding='utf-8'))
        self.assertEqual({}, data['labels'])
        self.assertEqual('sample', data['h_reference']['mode'])
        self.assertIsNone(data['h_mm'])
        self.assertEqual(dict(focus=None, without_name=None, trace=None, remove_restore=None),
                         data['contribution_checks'])
        self.assertEqual([], data['open_must_ids'])
        self.assertTrue(check_contribution_evidence(data))
        data['contribution_checks'].update(
            focus='The input is the only visible object in this panel.',
            without_name='The unlabelled shape still identifies the input state.',
            trace='The input block matches the source object. No result is attributed here.',
            remove_restore='Restoring the deleted label did not distinguish another input.')
        data['h_reference'].update(font='Arial', weight='regular')
        data.update(h_label='Hg', h_mm=20*width_mm/(4*WIDTH))
        data['gaps'][0].update(at='a:removed label slot', axis='visual',
                               reason='The original label is absent and has no opposing contour.',
                               effect='The input moves left and no empty title row remains.')
        path.write_text(json.dumps(data), encoding='utf-8')
        checker = Checker(run, run_path, 'a', 'draft')
        info = checker.font_objects['a'] = inspect_pptx(Path(compact[0]))
        check_evidence(checker, artifact, dict(pptx=Path(compact[0]), previews=[Path(compact[1])]))
        self.assertFalse([c for c in checker.checks if c['status'] != 'pass'], checker.checks)
        self.assertEqual(data, checker.strict_evidence['a'])
        self.assertIn('a.strict.height.receipt', checker.fingerprints)
        manual = next(c for c in checker.manual_checks if c['id'] == 'a.strict.visual')
        self.assertEqual('manual_required', manual['status'])
        self.assertEqual('sample', manual['evidence']['height_source'])
        self.assertEqual(data['contribution_checks'], manual['evidence']['contribution_checks'])
        self.assertEqual(['a_label'], manual['evidence']['trial_changes']['before_only'])
        self.assertTrue(manual['evidence']['visual_gaps'])

        # The same export with an unresolved finding may not pass the draft gate.
        pending = dict(data, open_must_ids=['SC-1'])
        path.write_text(json.dumps(pending), encoding='utf-8')
        blocked = Checker(run, run_path, 'a', 'draft')
        blocked.font_objects['a'] = info
        check_evidence(blocked, artifact, dict(pptx=Path(compact[0]), previews=[Path(compact[1])]))
        row = next(c for c in blocked.checks if c['id'] == 'a.strict.contribution_checks')
        self.assertEqual('fail', row['status'])
        self.assertIn('SC-1', str(row['evidence']))
        self.assertEqual(pending, json.loads(path.read_text(encoding='utf-8')))
        path.write_text(json.dumps(data), encoding='utf-8')

        self.assertAlmostEqual(data['h_mm'], validate_h(checker, data, 'final', info, width_mm))
        with self.assertRaises(ValueError):
            validate_h(checker, dict(data, h_reference=None), 'a', info, width_mm)
        artifact['version'] = 'v2'
        run_path.write_text(json.dumps(run), encoding='utf-8')
        subprocess.run([sys.executable, '-B', str(ROOT/'scripts/prepare_evidence.py'),
                        '--run', str(run_path), '--artifact', 'a', '--author', 'synthetic',
                        '--standard', *standard, '--compact', *compact, '--h-figure', *standard],
                       check=True, capture_output=True)
        page = json.loads((self.root/'reviews/a-v2.evidence.json').read_text(encoding='utf-8'))['h_reference']
        self.assertEqual('v1', page['version'])
        local = dict(data, h_reference=page, h_label='Source context')
        self.assertEqual(data['h_mm'], validate_h(checker, local, 'a', info, width_mm))
        with self.assertRaises(ValueError):
            validate_h(checker, dict(local, h_reference=dict(page, version='wrong')), 'a', info, width_mm)
        ref = data['h_reference']
        for invalid in [dict(h_label='absent'), dict(h_mm=0), dict(h_mm=data['h_mm']+.4),
                        dict(h_reference=None), dict(h_reference=dict(ref, font='')),
                        dict(h_reference=dict(ref, font='Calibri')),
                        dict(h_reference=dict(ref, weight='bold')),
                        dict(h_reference=dict(ref, sha256='stale')),
                        dict(pptx_sha256=sha256(Path(sample[0])))]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                validate_h(checker, dict(data, **invalid), 'final', info, width_mm)
        with self.assertRaises(ValueError):
            validate_h(checker, data, 'final', inspect_pptx(Path(sample[0])), width_mm)
        run['style']['font_sizes_pt']['label'] = 6
        with self.assertRaises(ValueError):
            validate_h(checker, data, 'final', info, width_mm)

    def test_bounded_contour_measurement(self):
        self.assertEqual(measure_gap(self.images['standard'], [.1,0,.9,1], WIDTH/10), 3.)
        with self.assertRaises(ValueError):
            measure_gap(self.images['standard'], [.1,.19,.9,.24], WIDTH/10)
        errors, findings = gap_checks([self.region], 'b', self.images, WIDTH/10, 1.)
        self.assertTrue(errors)
        self.assertEqual(findings[0]['current_h'], 1.6)
        self.region['reason'] = 'The remaining space prevents the title hiding the port.'
        self.assertFalse(gap_checks([self.region], 'b', self.images, WIDTH/10, 1.)[0])
        self.assertTrue(gap_checks([self.region], 'final', self.images, WIDTH/10, 1.)[0])

    def test_stale_render_receipt_and_layout_copy(self):
        png = self.images['standard']
        receipt = dict(schema_version=1, renderer=dict(name='synthetic test',version='test'),
                       input=dict(path=str(self.source), sha256=sha256(self.source)),
                       canvas=dict(width_pt=WIDTH, height_pt=HEIGHT, slide_count=1),
                       exports=[dict(path=str(png), sha256=sha256(png), slide=1,
                                     width_px=WIDTH, height_px=HEIGHT)])
        (self.root/'render_receipt.json').write_text(json.dumps(receipt),encoding='utf-8')
        item = dict(pptx=str(self.source), png=str(png), sha256=sha256(png))
        args = (self.root/'run.json', item, WIDTH, lambda key, path: None)
        _trial(*args)
        with self.assertRaises(ValueError):
            compare_trials(self.info, self.info)
        write_pptx(self.source, chart_size=(165,98))
        compare_trials(self.info, inspect_pptx(self.source))
        with self.assertRaises(ValueError):
            _trial(*args)
        write_pptx(self.source, omit='b_read')
        with self.assertRaises(ValueError):
            compare_trials(self.info, inspect_pptx(self.source))

    def test_contributing_artist_may_not_review(self):
        self.data['contributors'] = [self.meta['blind_read']['reader_id']]
        self.assertTrue(review_checks(self.data, self.meta, 'current', ''))

    def test_workflow_dispatches_unprompted_read_before_visual_and_source_questions(self):
        # Verify the dispatch contract. Actual reader isolation still needs call records.
        workflow = (ROOT/'workflow.md').read_text(encoding='utf-8-sig')
        stage = workflow.split('## 阶段八', 1)[1].split('## 阶段九', 1)[0]
        self.assertIn('fork_turns="none"', stage)
        self.assertIn('templates/review.template.md', stage)
        handoff = ['「第一轮指令」首段引文', '保存自由复述', '纯图补问', '保存补答', '「第二轮指令」']
        offsets = [stage.index(part) for part in handoff]
        self.assertEqual(sorted(offsets), offsets)

        template = (ROOT/'templates/review.template.md').read_text(encoding='utf-8-sig')
        first, second = template.split('### 第一轮指令', 1)[1].split('### 第二轮指令', 1)
        opening, followup = first.split('**保存自由首答后', 1)
        quotes = [line for line in opening.splitlines() if line.startswith('>')]
        self.assertEqual(1, len(quotes))
        for term in ('图片', '阅读宽度', '范围', '自由复述', '停下'):
            self.assertIn(term, quotes[0])
        neutral = '看完这张图，你觉得作者最想让你记住什么？你先注意到了哪里？'
        self.assertEqual(1, quotes[0].count(neutral))
        self.assertNotRegex(quotes[0].replace(neutral, ''), r'[?？]|贡献|预期|论文|图注|密度|结论|框架|指标|图标|删除')
        self.assertIn('不检索', quotes[0])
        self.assertEqual([str(i) for i in range(1, 6)],
                         [line[2] for line in followup.splitlines() if line.startswith('> ') and line[2].isdigit()])
        paper, disclosed = second.split('**保存独立归纳后', 1)
        paper_prompt = [line for line in paper.splitlines() if line.startswith('>')]
        self.assertEqual(1, len(paper_prompt))
        for term in ('论文', '独立归纳', '参照', '贡献', '优势', '条件', '停下'):
            self.assertIn(term, paper_prompt[0])
        for term in ('design.md', 'Contribution Coverage', 'Contribution Salience'):
            self.assertNotIn(term, paper_prompt[0])
            self.assertIn(term, disclosed)
        self.assertIn('接收端', followup)
        self.assertIn('共享定义', followup)
        self.assertRegex(stage, r'去向|接收端|流向|在哪里结束')
        self.assertRegex(stage, r'共享.{0,4}定义')
        for term in ('分支', '图标', '端口', '内部框', '结论行', '空槽', '四边'):
            self.assertIn(term, followup)
            self.assertIn(term, stage)
        for term in ('论文', '原始复述', '证据', '视觉修改', '误读', '关闭标准', 'visual_review'):
            self.assertIn(term, second)

    def test_reviewer_ownership_and_old_hash(self):
        self.assertFalse(review_checks(self.data, self.meta, 'current', ''))
        self.assertTrue(review_checks(self.data, self.meta, 'changed', ''))
        self.assertTrue(review_checks(self.data, self.meta, 'current', '', [self.meta]))
        self.meta['blind_read']['reader_id'] = '/root'
        self.assertTrue(review_checks(self.data, self.meta, 'current', ''))

    def test_unresolved_issue_cannot_become_optional(self):
        for note in ('| F03-O3 | optional，保留现版 | whitespace |',
                     '| R1 | must/open | text |', '| D2 | 必改 | no matching evidence |'):
            self.assertTrue(review_checks(self.data, self.meta, 'current', note))
        issue = dict(id='D2',state='closed',basis='The label has been removed from the second branch.')
        self.meta['verdict']['issues'] = [issue]
        self.assertFalse(review_checks(self.data, self.meta, 'current', '| D2 | 已关闭 | text |'))
        issue['state'] = 'open'
        self.assertTrue(review_checks(self.data, self.meta, 'current', ''))

    def test_self_check_copy_and_reused_verdict(self):
        panel = deepcopy(self.meta)
        panel.update(scope='a',reviewer_agent_id='/root/another')
        panel['blind_read'].update(reader_id='/root/another', first_response='Object at left')
        self.assertTrue(review_checks(self.data, self.meta, 'current', '', [panel]))
        self.meta['verdict']['spacing'] = self.region['effect']
        self.assertTrue(review_checks(self.data, self.meta, 'current', ''))

    def test_whole_page_needs_its_own_follow_up(self):
        self.meta.update(scope='final')
        self.meta['blind_read']['follow_up'] = 'The outgoing branch rejoins the lower port.'
        panel = deepcopy(self.meta)
        panel.update(scope='b', reviewer_agent_id='/root/local')
        panel['blind_read'].update(reader_id='/root/local', first_response='The left input splits twice.')
        panel['verdict'].update(text='The input label identifies the lower copy.',
                                spacing='The branch labels remain distinct at the narrower gap.')
        self.assertTrue(review_checks(self.data, self.meta, 'current', '', [panel]))
        self.meta['blind_read']['follow_up'] = 'Both outputs lead to the final measured group on the right.'
        self.assertFalse(review_checks(self.data, self.meta, 'current', '', [panel]))

    def test_changed_export_requires_new_first_reader_even_after_directed_review(self):
        old = dict(scope='b', version='v1', reviewer_agent_id='/root/first',
                   blind_read=dict(reader_id='/root/blind'), preview_sha256s={'old.png':'aa'})
        (self.root/'b-v1.md').write_text('```json\n'+json.dumps(old)+'\n```', encoding='utf8')
        for reader in ('/root/first', '/root/blind'):
            current = dict(preview_sha256s={'new.png':'bb'}, blind_read=dict(reader_id=reader))
            with self.assertRaisesRegex(ValueError, 'fresh blind reader'):
                unresolved_history(self.root, 'b', 'v2', current)
        current['blind_read']['reader_id'] = '/root/new'
        self.assertFalse(unresolved_history(self.root, 'b', 'v2', current))

    def test_carry_open_ids_without_fabricating_old_closures(self):
        def record(v, ids, issues):
            meta = dict(scope='b', version=v, open_must_ids=ids, verdict=dict(issues=issues))
            (self.root/('b-'+v+'.md')).write_text('```json\n'+json.dumps(meta)+'\n```', encoding='utf-8')
        record('v1', ['S1'], [dict(id='T1', state='open', basis='A redundant note')])
        record('v2', [], [])
        self.assertEqual(unresolved_history(self.root, 'b', 'v3'), {'S1', 'T1'})
        record('v3', [], [dict(id='S1', state='closed', basis='Reduced the spacing under the title.')])
        self.assertEqual(unresolved_history(self.root, 'b', 'v4'), {'T1'})
        record('v4', [], [dict(id='T1', state='closed', basis='The redundant note was removed.')])
        self.assertFalse(unresolved_history(self.root, 'b', 'v5'))


class TestContributionReview(unittest.TestCase):
    def setUp(self):
        self.required = dict(contribution_ids=['S', 'T'], lead_ids=['S'])
        self.record = dict(
            first_focus='第一眼看到中间两个出口接在同一条扫描线上。',
            paper_claim='图 2 的共用扫描替代重复读入，表 3 只测了相同输入下的读取次数。',
            prominent=True,
            items={
                'S': dict(seen='spontaneous', reading='首答指出两路读同一份输入。',
                          anchor='中间一条扫描线同时接两个出口。', evidence='图 2 的操作示意支持共用扫描。'),
                'T': dict(seen='prompted', reading='追问后才看到读取次数的比较。',
                          anchor='右栏同输入下从两次到一次。', evidence='表 3 仅支持本输入下读取次数减少。')})
        self.meta = dict(
            blind_read=dict(image_only=True, first_response='两路共用一次扫描，先看到中间的两条出口。',
                            follow_up='追问比较条件才看见右栏对照的输入相同。'),
            policy_checks=dict(text=dict(contribution_review=self.record)))

    def test_self_reading_requires_four_distinct_observations_and_no_open_issues(self):
        checks = dict(focus='先看到两路汇合处。', without_name='遮住标题仍能认出共享输入。',
                      trace='出口回溯到同一输入，原图 2 所示。', remove_restore='恢复同输入限定后读数可比。')
        self.assertTrue(check_contribution_evidence(dict(contribution_checks=checks)))
        self.assertFalse(check_contribution_evidence(dict(contribution_checks=checks, open_must_ids=[])))
        for invalid in (None, {}, dict(checks, focus=None), dict(checks, trace='贡献清晰，重点突出。'),
                        dict(checks, without_name='__OBSERVATION__'), dict(checks, trace=checks['focus']),
                        dict(checks, remove_restore='已检查')):
            with self.subTest(invalid=invalid):
                self.assertTrue(check_contribution_evidence(dict(contribution_checks=invalid, open_must_ids=[])))
        for pending in (['M1'], '[]', None):
            with self.subTest(pending=pending):
                self.assertTrue(check_contribution_evidence(dict(contribution_checks=checks, open_must_ids=pending)))

    def test_coverage_and_free_recall_are_independent(self):
        self.assertFalse(check_contribution_review(self.meta, self.required, 'final'))
        # Not every change must occur in the first sentence, even with multiple lead IDs.
        multi = dict(self.required, lead_ids=['S', 'T'])
        self.assertFalse(check_contribution_review(self.meta, multi, 'final'))
        self.record['items']['S']['seen'] = 'prompted'
        self.record['items']['T']['seen'] = 'spontaneous'
        findings = check_contribution_review(self.meta, self.required, 'final')
        self.assertTrue(any('Salience' in f for f in findings))
        self.assertFalse(check_contribution_review(self.meta, self.required, 'b'))
        self.record['items']['S']['seen'] = 'spontaneous'
        for state in ('missing', 'misread', 'after_disclosure', 'pass', None):
            with self.subTest(state=state):
                self.record['items']['T']['seen'] = state
                original = deepcopy(self.meta)
                findings = check_contribution_review(self.meta, self.required, 'final')
                self.assertTrue(findings)
                if state in ('missing', 'misread', 'after_disclosure'):
                    self.assertTrue(any('must' in f and state in f for f in findings))
                self.assertEqual(original, self.meta)

    def test_review_is_bound_to_just_the_current_scope(self):
        auxiliary = dict(contribution_ids=[], lead_ids=[])
        support = dict(contribution_ids=['T'], lead_ids=[])
        self.assertTrue(check_contribution_review(self.meta, support, 'c'))
        del self.record['items']['S']
        self.assertFalse(check_contribution_review(self.meta, support, 'c'))
        self.assertTrue(check_contribution_review(self.meta, support, 'final'))
        self.assertTrue(check_contribution_review(self.meta, self.required, 'final'))
        self.record['items'].clear()
        self.assertFalse(check_contribution_review(self.meta, auxiliary, 'a'))
        for invalid in (None, {}, dict(auxiliary, lead_ids=['S']), dict(auxiliary, contribution_ids=''),
                        dict(auxiliary, lead_ids=[{}]), dict(auxiliary, contribution_ids=['T', 'T'])):
            with self.subTest(invalid=invalid):
                self.assertTrue(check_contribution_review(self.meta, invalid, 'a'))
        self.record['prominent'] = False
        self.assertTrue(check_contribution_review(self.meta, auxiliary, 'a'))

    def test_missing_or_generic_answers_do_not_substitute_for_review(self):
        for obj, key, invalid in (
                (self.meta['blind_read'], 'image_only', [False, 1]),
                (self.meta['blind_read'], 'first_response', [None, '待填写', self.meta['blind_read']['follow_up']]),
                (self.meta['blind_read'], 'follow_up', ['', 'pass', '__FOLLOW_UP__']),
                (self.record, 'first_focus', ['主线突出', '已检查', None]),
                (self.record, 'paper_claim', ['贡献明确', '无问题。', 'The contribution is clear.', True]),
                (self.record, 'prominent', [False, None, 'true', 1]),
                (self.record['items']['T'], 'reading', ['优势明显', '10%', '...']),
                (self.record['items']['T'], 'anchor', ['TODO: locate', '图标大小合理']),
                (self.record['items']['T'], 'evidence', ['同上', 'N/A', '__EVIDENCE__']),
                (self.record, 'items', [None, [], {'S': None, 'T': None}])):
            original = obj.pop(key)
            with self.subTest(key=key, value='absent'):
                self.assertTrue(check_contribution_review(self.meta, self.required, 'final'))
            for value in invalid:
                with self.subTest(key=key, value=value):
                    obj[key] = value
                    self.assertTrue(check_contribution_review(self.meta, self.required, 'final'))
            obj[key] = original

    def test_reviewer_template_does_not_supply_answers(self):
        template = (ROOT/'templates/review.template.md').read_text(encoding='utf-8-sig')
        fence = chr(96) * 3
        meta = json.loads(template.split(fence + 'json', 1)[1].split(fence, 1)[0])
        record = meta['policy_checks']['text']['contribution_review']
        self.assertIn('follow_up', meta['blind_read'])
        self.assertEqual(set(self.record), set(record))
        self.assertIsNone(record['prominent'])
        self.assertIsNone(record['items']['__CONTRIBUTION_ID__']['seen'])
        self.assertTrue(check_contribution_review(meta, self.required, 'final'))


if __name__ == '__main__':
    unittest.main()
