"""Record the original Performance size before increasing the result count."""
import argparse
import json
import math
import os
from pathlib import Path
import sys
from contribution_policy import verify_framework

from drawing_policy import measure_reference
from workflow_common import load_run, replace_run, sha256


def freeze(run_path, path):
    original = sha256(Path(run_path).expanduser())
    run, run_path = load_run(run_path)
    cfg = run.get('drawing', {}).get('performance')
    if not isinstance(cfg, dict) or 'baseline' not in cfg:
        raise ValueError('Add the drawing fields from run.template.json before locking the reference')
    if cfg['baseline'] is not None:
        raise ValueError('Already locked. Reuse the pre-expansion baseline. Do not rebase for additional groups.')
    verify_framework(run, run_path)
    if path.suffix.lower() != '.pptx' or not path.is_file():
        raise ValueError('Expected a saved, original layout PPTX')
    canvas = run['canvas']
    if not all(type(canvas[k]) in (int, float) and math.isfinite(canvas[k]) and canvas[k]>0
               for k in ('width_pt','height_pt','paper_width_mm')):
        raise ValueError('Configure positive canvas and paper dimensions first')
    digest = sha256(path)
    size = measure_reference(path, canvas)
    if sha256(path) != digest:
        raise ValueError('Reference changed during measurement')
    try:
        stored = Path(os.path.relpath(path,run_path.parent)).as_posix()
    except ValueError:
        stored = str(path)
    cfg['baseline'] = {'path':stored,'sha256':digest,'size':size,'canvas':canvas}
    replace_run(run_path, run, original)
    return cfg['baseline']


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run',required=True)
    parser.add_argument('--baseline',required=True,type=Path,help='Full-size layout or previous PPTX with Panel_d or d_ objects')
    args=parser.parse_args()
    try:
        print(json.dumps(freeze(args.run,args.baseline.resolve()),ensure_ascii=False))
    except Exception as exc:
        print(json.dumps({'status':'fail','error':str(exc)},ensure_ascii=False))
        sys.exit(1)
