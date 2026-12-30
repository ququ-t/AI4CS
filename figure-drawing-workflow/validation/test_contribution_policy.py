"""Selection, source binding and actual native shape coverage. Only disposable runs."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from contribution_fixture import CORE, COMPARISONS, FAMILIES, ROOT, bind, record
from contribution_policy import checkpoint, verify_framework
from drawing_policy import contribution_anchors, split_scope
from test_drawing_policy import write_pptx
from workflow_common import inspect_pptx, replace_run, sha256


class ContributionPolicyTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory(dir=ROOT/'validation')
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        self.path = base/'run.json'
        self.design = base/'design.md'
        self.paper = base/'study.md'
        self.paper.write_text('Synthetic example, input and output. Retain the indicated objects.', encoding='utf8')
        self.scheme = base/'scheme.md'
        self.scheme.write_text('Synthetic overview', encoding='utf8')
        self.run_data = json.loads((ROOT/'templates/run.template.json').read_text(encoding='utf8'))
        self.run_data.update(library_path='.')
        self.run_data['paper'].update(id='Cases', draft='study.md')
        self.run_data['framework'].update(category=FAMILIES[0], variant='overview', scheme_paths=['scheme.md'])
        self.visual = {'a':['a_input'], 'b':['b_icon']}
        self.deck = base/'test.pptx'

    def cli(self, tool, *args, success=True):
        result = subprocess.run([sys.executable, '-B', '-X', 'utf8', ROOT/'scripts'/tool, *args],
                                capture_output=True, text=True, encoding='utf8', timeout=20)
        self.assertEqual(result.returncode, 0 if success else 1, result.stdout + result.stderr)
        return result

    def save(self):
        self.path.write_text(json.dumps(self.run_data), encoding='utf8')

    def read(self):
        return json.loads(self.path.read_text(encoding='utf8'))

    def setup_ready(self):
        bind(self.path, self.run_data, self.visual)
        self.claims = self.run_data['drawing']['contributions']
        self.fw = self.run_data['framework']

    def test_new_run_actual_template_then_two_separate_commands(self):
        self.cli('init_run.py', '--run-dir', self.path.parent, '--paper', self.paper, '--paper-id', 'Cases',
                 '--library', self.path.parent, '--width-pt', '504', '--height-pt', '288')
        args = ('--run', self.path, '--stage')
        self.cli('contribution_policy.py', *args, 'selection', success=False)
        self.run_data = self.read()
        self.assertEqual(self.run_data['drawing']['contributions'], {})
        self.run_data['drawing']['contributions'] = {'retain': record({})}
        self.save()
        doc = self.design.read_text(encoding='utf8')
        for key, value in CORE.items():
            doc = doc.replace('- '+key+' —\n', '- '+key+' — '+value+'\n')
        self.design.write_text(doc, encoding='utf8')
        self.cli('contribution_policy.py', *args, 'framework', success=False)
        self.cli('contribution_policy.py', *args, 'selection')
        self.run_data = self.read()
        fw = self.run_data['framework']
        self.assertIsNone(fw['basis_sha256'])
        fw.update(category=FAMILIES[0], variant='overview', scheme_paths=['scheme.md'])
        self.save()
        self.cli('contribution_policy.py', *args, 'framework', success=False)
        for key, row in zip(FAMILIES, COMPARISONS):
            doc = doc.replace('| '+key+' | | | | |', '| '+key+' | '+' | '.join(row)+' |')
        for key, value in [('Selected Framework', FAMILIES[0]+' / overview — trace the selected objects'),
                           ('Closest Alternative', 'Duplicate inputs imply another method'),
                           ('Layout Adaptation', 'Center the handoff to the receiver'),
                           ('Panel Mapping', 'Input and output belong to a and b')]:
            doc = doc.replace('- '+key+' —\n', '- '+key+' — '+value+'\n')
        self.design.write_text(doc, encoding='utf8')
        self.cli('contribution_policy.py', *args, 'framework')
        self.assertEqual(verify_framework(self.read(), self.path)['selection_sha256'], fw['selection_sha256'])
        self.assertFalse(list(self.path.parent.rglob('*.pptx')))

    def test_early_choice_first_run_and_unearned_resume_are_blocked(self):
        self.setup_ready()
        self.fw.update(selection_sha256=None, basis_sha256=None)
        self.save()
        for resume in (False, True):
            with self.assertRaises(ValueError):
                checkpoint(self.path, 'selection', resume)
        for key in ('category', 'variant', 'scheme_paths', 'reference_paths'):
            self.fw[key] = None if key in ('category', 'variant') else []
        self.save()
        with self.assertRaisesRegex(ValueError, 'filled before'):
            checkpoint(self.path, 'selection')
        self.assertIsNone(self.read()['framework']['selection_sha256'])

    def test_visual_preselection_and_changed_candidate_notes(self):
        self.setup_ready()
        doc = self.design.read_text(encoding='utf8')
        self.design.write_text(doc.replace('### Core message', '### Core message\nNew primary restriction'),
                               encoding='utf8')
        with self.assertRaisesRegex(ValueError, 'stale selection'):
            checkpoint(self.path, 'framework')
        self.design.write_text(doc.split('### Framework choice')[0] +
                               '### Framework choice\n| Candidate | Focus | Cost | Evidence | Decision |\n'
                               '|---|---|---|---|---|\n| A | | | | |\n## Panel plan', encoding='utf8')
        self.run_data['framework'] = dict(category=None, variant=None, scheme_paths=[], reference_paths=[])
        self.save()
        with self.assertRaisesRegex(ValueError, 'visual plan'):
            checkpoint(self.path, 'selection')

    def test_changed_paper_or_selection_must_reopen_comparison(self):
        self.setup_ready()
        old = verify_framework(self.run_data, self.path)
        self.paper.write_text('Revised example, input and output', encoding='utf8')
        with self.assertRaisesRegex(ValueError, 'stale selection'):
            checkpoint(self.path, 'framework')
        changed = checkpoint(self.path, 'selection', resume=True)
        self.assertNotEqual(changed['selection_sha256'], old['selection_sha256'])
        self.assertIsNone(changed['basis_sha256'])
        with self.assertRaisesRegex(ValueError, 'stale framework'):
            verify_framework(self.read(), self.path)
        self.assertNotEqual(checkpoint(self.path, 'framework')['basis_sha256'], old['basis_sha256'])
        doc = self.design.read_text(encoding='utf8')
        self.design.write_text(doc.replace(CORE['Core Contribution'], 'New central finding under a fixed budget'),
                               encoding='utf8')
        with self.assertRaisesRegex(ValueError, 'stale selection'):
            checkpoint(self.path, 'framework')

    def test_placeholders_generic_choice_and_missing_evidence_are_not_decisions(self):
        self.setup_ready()
        original = self.design.read_text(encoding='utf8')
        for field, bad in [(CORE['Main Visual Question'], '__QUESTION__'),
                           (CORE['Selection rationale'], 'pending'),
                           (CORE['Required Evidence'], 'manuscript locators, conditions, results, exceptions and gaps.'),
                           (COMPARISONS[2][3], '该框架适合本文'), (COMPARISONS[3][0], '')]:
            self.design.write_text(original.replace(field, bad), encoding='utf8')
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                verify_framework(self.run_data, self.path)
        self.design.write_text(original, encoding='utf8')
        for bad in [[], [{'kind':'example','scope':'case','source':None,'limits':'this split only'}]]:
            self.claims['retain']['evidence'] = bad
            self.save()
            with self.assertRaises(ValueError):
                checkpoint(self.path, 'selection', resume=True)

    def test_new_library_requires_actual_families_and_current_files(self):
        self.setup_ready()
        self.fw['active_families'] = list(FAMILIES)+['E_measurement']
        self.fw['guide_path'] = self.scheme.name
        self.save()
        with self.assertRaisesRegex(ValueError, 'all current family'):
            checkpoint(self.path, 'framework')
        doc = self.design.read_text(encoding='utf8').replace('- Selected Framework',
            '| E_measurement | Observed difference | Example only | Missing source | Obscures receiver |\n- Selected Framework')
        self.design.write_text(doc, encoding='utf8')
        checkpoint(self.path, 'framework')
        self.scheme.write_text('New constraints', encoding='utf8')
        with self.assertRaisesRegex(ValueError, 'stale framework'):
            verify_framework(self.read(), self.path)

    def test_outside_library_and_unverified_active_guide(self):
        self.setup_ready()
        self.fw['active_families'] = list(FAMILIES)
        self.save()
        with self.assertRaisesRegex(ValueError, 'guide_path'):
            checkpoint(self.path, 'framework')
        self.fw['guide_path'] = self.scheme.name
        self.fw['reference_paths'] = [str(ROOT/'workflow.md')]
        self.save()
        with self.assertRaisesRegex(ValueError, 'current library'):
            checkpoint(self.path, 'framework')

    def test_discovery_dataset_and_shared_supported_relationships(self):
        self.setup_ready()
        self.claims['retain'].update(problem='Unobserved selection errors in one task',
                                     change='Measurement of false exclusions at the receiver',
                                     effect='The example exposes false exclusions')
        self.claims['retain']['evidence'][0].update(kind='observation', scope='observed')
        self.save()
        checkpoint(self.path, 'selection', resume=True)
        self.claims['retain'].update(problem='Missing coverage of rare input states',
                                     change='New benchmark includes previously absent input states',
                                     effect='Can measure behavior on these added cases')
        self.save()
        checkpoint(self.path, 'selection', resume=True)
        for i in range(4):
            self.claims[str(i)] = dict(record(self.visual), priority='support', problem=f'Uncovered input case {i}')
        self.save()
        checkpoint(self.path, 'selection', resume=True)
        checkpoint(self.path, 'framework')
        write_pptx(self.deck)
        buckets, _ = split_scope(inspect_pptx(self.deck), 'final')
        errors, contributions, locations = contribution_anchors(
            self.run_data['drawing'], 'final', buckets, self.run_data['canvas'])
        self.assertFalse(errors)
        self.assertEqual(len(contributions), 5)
        self.assertEqual(len(locations['retain']), 2)
        del self.claims['1']
        self.save()
        with self.assertRaisesRegex(ValueError, 'stale selection'):
            checkpoint(self.path, 'framework')

    def test_no_inference_from_structure_case_or_system_to_other_scopes(self):
        self.setup_ready()
        ref = self.claims['retain']['evidence'][0]
        for kind, good, bad in [('structure','design','system'), ('proof','conditional','system'),
                                ('example','case','observed'), ('end_to_end','system','local'),
                                ('controlled','local','system')]:
            ref.update(kind=kind, scope=good)
            self.save()
            checkpoint(self.path, 'selection', resume=True)
            ref.update(scope=bad)
            self.save()
            with self.subTest(kind=kind), self.assertRaisesRegex(ValueError, 'unsupported evidence'):
                checkpoint(self.path, 'selection', resume=True)
        ref.update(kind='motivation', scope='hypothesis')
        self.save()
        with self.assertRaisesRegex(ValueError, 'motivation alone'):
            checkpoint(self.path, 'selection', resume=True)

    def test_old_work_reuses_content_but_cannot_skip_unperformed_checks(self):
        self.setup_ready()
        for key in ('basis_sha256', 'selection_sha256'):
            self.fw.pop(key)
        write_pptx(self.deck)
        self.run_data['panels'][0]['pptx_path'] = self.deck.name
        self.save()
        old = sha256(self.deck)
        with self.assertRaisesRegex(ValueError, 'stale selection'):
            verify_framework(self.run_data, self.path)
        checkpoint(self.path, 'selection', resume=True)
        self.assertIsNone(self.read()['framework']['basis_sha256'])
        checkpoint(self.path, 'framework')
        verify_framework(self.read(), self.path)
        self.fw.update(selection_sha256=None, basis_sha256=None)
        self.save()
        self.assertIsNone(checkpoint(self.path, 'selection', resume=True)['basis_sha256'])
        self.assertEqual(old, sha256(self.deck))
        self.assertEqual(self.read()['panels'][0]['user_confirmation']['status'], 'pending')
        self.assertIsNone(self.read()['panels'][0]['review_report_path'])

    def test_actual_pptx_many_to_one_one_to_many_local_and_final(self):
        self.setup_ready()
        write_pptx(self.deck)
        buckets, _ = split_scope(inspect_pptx(self.deck), 'final')
        self.claims['second'] = dict(record({'b':['b_icon']}), priority='support')
        self.claims['retain']['visual']['b'] = ['b_icon','b_read']
        def audit(aid):
            return contribution_anchors(self.run_data['drawing'], aid, buckets, self.run_data['canvas'])
        self.assertFalse(audit('final')[0])
        self.assertEqual(audit('c')[1], {})
        self.assertEqual(set(audit('a')[1]), {'retain'})
        self.assertEqual(set(audit('b')[1]), {'retain', 'second'})
        self.assertEqual(len(audit('final')[2]['retain']), 3)
        for name in ('missing','a_input'):
            self.claims['second']['visual']['b'] = [name]
            self.assertFalse(audit('a')[0])
            self.assertTrue(audit('final')[0])
        self.claims['second']['visual'] = {'c':['c_label']}
        self.assertTrue(audit('final')[0])
        self.claims['second']['visual'] = {'missing':['c_scope']}
        self.assertTrue(audit('final')[0])

    def test_group_anchor_and_invisible_or_broken_assembly(self):
        self.setup_ready()
        write_pptx(self.deck)
        buckets, _ = split_scope(inspect_pptx(self.deck), 'final')
        shape = next(o for o in buckets['a'] if o['name']=='a_input')
        shape['parents'] = ['a_pair']
        cfg = self.run_data['drawing']
        self.claims['retain']['visual'] = {'a':['a_pair']}
        def issues():
            return contribution_anchors(cfg,'final',buckets,self.run_data['canvas'])[0]
        self.assertFalse(issues())
        for k in ('off_canvas','hidden','graphic_invisible'):
            shape[k] = True
            self.assertTrue(issues(), k)
            shape[k] = False
        alias = dict(shape, name='other', parents=['a_other', 'a_pair'])
        buckets['a'].append(alias)
        self.assertTrue(issues())
        buckets['a'].remove(alias)
        shape['parents'] = []
        self.assertTrue(issues())

    def test_concurrent_change_during_checkpoint_is_not_overwritten(self):
        self.setup_ready()
        old = sha256(self.path)
        self.fw['variant'] = 'Revised independently'
        self.save()
        with self.assertRaisesRegex(ValueError, 'changed during validation'):
            replace_run(self.path, {}, old)
        self.assertEqual(self.read(), self.run_data)
        import os
        real = os.replace
        calls = []
        def replace_once(src, dst):
            calls.append(src)
            if len(calls) == 1:
                raise PermissionError('brief lock')
            real(src, dst)
        with patch('workflow_common.os.replace', side_effect=replace_once):
            replace_run(self.path, self.run_data, sha256(self.path))
        self.assertEqual(len(calls), 2)
        self.assertFalse(list(self.path.parent.glob('.run-*.tmp')))


if __name__ == '__main__':
    unittest.main()
