"""Integration check on the real standalone 9, 5 and 4 exports. No authorizations.

Read the outputs of visual_regression.py, then use a disposable configuration.
The test key below is specific to these synthetic shapes, not a paper template.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from strict_review import _mask
from workflow_common import sha256


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', required=True, type=Path, help='Folder containing exports 9 and 5')
    parser.add_argument('--reference', type=Path, help='Folder containing export 4 if separate')
    args = parser.parse_args()

    def pair(n):
        folder = ((args.reference if n == 4 and args.reference else args.out)/str(n)).resolve()
        return folder/'fixture.pptx', folder/'render/slide_001.png'

    def call(script, *args):
        proc = subprocess.run([sys.executable, '-B', '-X', 'utf8', ROOT/'scripts'/script, *args],
                              capture_output=True, encoding='utf-8')
        if proc.returncode:
            raise RuntimeError(proc.stderr or proc.stdout)

    from contribution_fixture import bind

    sample, standard, compact = map(pair, (4, 9, 5))
    receipt = compact[1].parent/'render_receipt.json'
    raw = json.loads(receipt.read_text(encoding='utf-8-sig'))
    with TemporaryDirectory(dir=ROOT/'validation') as tmp:
        base = Path(tmp)
        run = json.loads((ROOT/'templates/run.template.json').read_text(encoding='utf-8-sig'))
        config = base/'run.json'
        run['paper'].update(id='synthetic-visibility-test', draft=str(compact[0].parent/'caption.txt'))
        run.update(output_dir=tmp, library_path=str(ROOT/'validation'), design_path=str(Path(__file__).resolve()),
                   current_version='fixture', stage='draft')
        run['framework'].update(category='A_system_overview', variant='object tracking test',
                                scheme_paths=[str(ROOT/'validation/visual_regression.py')])
        run['canvas'].update(width_pt=154*72/25.4, height_pt=76, paper_width_mm=154)
        run['style']['font_sizes_pt'].update(label=6.5, caption=7.4, detail=6.5)
        run['panels'][1].update(version='fixture', source_files=[str(ROOT/'validation/visual_regression.py')],
            pptx_path=str(compact[0]), caption_path=str(compact[0].parent/'caption.txt'),
            render_receipt_path=str(receipt), preview_paths=[row['path'] for row in raw['exports']])
        drawing = run['drawing']
        drawing['text_plan']['b'].update(role='Show which markers remain', parent_title='(a) Selection',
            explanation='The middle light circle is absent from the right group.',
            takeaway='Both dark marks remain.', placement='b_move connects b_in0..2 and b_out0..1.',
            grouping='Three circles on the left, two on the right in the shared selection region.',
            source='Synthetic cases 9 and 5, no experiment or selection algorithm.', paired=False)
        drawing['method_steps'] = ['Retain both dark markers']
        drawing['icons'] = [dict(panel='b', object=name, meaning='Candidate in input set',
                origin='native', source='visual_regression.py, case 5, native ellipse',
                license='Original test geometry', library_search='Controlled shape test, no library artwork')
                for name in ('b_in0','b_in1','b_in2')]
        bind(config, run, {'b': ['b_in0', 'b_in1', 'b_in2', 'b_out0', 'b_out1']})
        scope = ['--run', config, '--artifact', 'b']
        call('prepare_evidence.py', *scope, '--author', 'synthetic-test-generator',
             '--standard', *standard, '--compact', *compact, '--h-sample', *sample)
        evidence = base/'reviews/b-fixture.evidence.json'
        data = json.loads(evidence.read_text(encoding='utf-8'))
        assert data['labels'] == {}
        mask = _mask(sample[1], sha256(sample[1]))
        bounds = mask.getbbox()
        data.update(h_label='Hg', h_mm=(bounds[3]-bounds[1])*154/mask.width)
        data['h_reference'].update(font='Arial', weight='regular')
        data['contribution_checks'] = dict(
            focus='The two dark marks remain on the right while the pale mark disappears.',
            without_name='The marks and transfer are visible without a local method name.',
            trace='Three input circles lead to two dark circles, with no claim about speed or selection accuracy.',
            remove_restore='Compare the trial with Filter and the reflowed pair. Both retain the two dark marks.')
        data['gaps'] = [dict(at='b:first and second input circles', axis='x',
            standard=[.235,.33,.34,.47], compact=[.36,.33,.44,.47], current=[.36,.33,.44,.47],
            effect='Moving the circles closer shortens the input row and connector while retaining all states.',
            reason='Keep the light middle candidate separate from its dark neighbors.'),
            dict(at='b:removed Filter row', axis='visual',
                 effect='The label is gone, the arrow now spans 20 pt instead of 70 pt.',
                 reason='The former text row lacks a facing edge on the new layout.')]
        evidence.write_text(json.dumps(data), encoding='utf-8')
        for stage in ('design', 'build', 'draft'):
            report = base/(stage+'.json')
            call('check_figure.py', *scope, '--stage', stage, '--output', report)
            result = json.loads(report.read_text(encoding='utf-8'))
            assert result['status'] == 'pass', result['checks']
            print(stage, result['status'], len(result['checks']), 'objective checks')
        checks = {r['id']:r for r in result['checks']}
        manual = {r['id']:r for r in result['manual_checks']}
        assert not checks['b.rendered_text_metrics']['evidence']['applicable']
        assert checks['b.strict.labels']['status'] == 'pass'
        assert manual['b.strict.visual']['status'] == 'manual_required'
        geometry = manual['b.policy.grouping']['evidence']['layout_geometry']
        assert abs(geometry['h_mm'] - data['h_mm']) < 1e-5
        gap = checks['b.strict.gaps']['evidence']['gaps'][0]['mm']
        assert gap['standard'] > gap['current'] > 0
        print('Input gap in mm', gap, 'Arrow length in mm', geometry['arrows'][0]['path_mm'])
        print('Image-only reading, region ownership and science still need independent review.')


if __name__ == '__main__':
    main()
