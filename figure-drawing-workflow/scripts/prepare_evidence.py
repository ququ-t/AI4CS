"""List every visible native text shape. Never pre-fill a review or a reason."""
import argparse
import json
import os
from pathlib import Path
from strict_review import CONTRIBUTION_CHECKS, compare_trials, evidence_path, inventory
from space_gate import stacked_regions
from workflow_common import get_artifact, inspect_pptx, load_run, resolve_path, sha256


def prepare(path, scope, author, standard, compact, contributors=(), sample=None, figure=None):
    run, path = load_run(path)
    a = get_artifact(run, scope)
    dest = evidence_path(path, a)
    if dest.resolve().parent != (path.parent / "reviews").resolve():
        raise ValueError("Invalid version or review directory")
    if dest.exists():
        raise FileExistsError(f"Preserve the existing evidence. Open {dest} or start a new version.")
    def locator(p):
        try:
            return Path(os.path.relpath(p, path.parent)).as_posix()
        except ValueError:
            return str(p)
    def trial(source):
        native, png = [resolve_path(path, p) for p in source]
        return dict(pptx=locator(native), png=locator(png), sha256=sha256(png))
    compare_trials(*(inspect_pptx(resolve_path(path, v[0])) for v in [standard, compact]))
    pptx = resolve_path(path, a["pptx_path"])
    info = inspect_pptx(pptx)
    labels = {name:dict(text=row["text"], role=None, target=None, loss=None)
              for name,row in inventory(info).items()}
    gaps = [dict(at=key+":", axis=None, standard=[], compact=[], current=[], effect=None, reason=None)
            for key in (["a","b","c","d","layout"] if scope=="final" else [scope])]
    data = dict(author=author, contributors=list(contributors), pptx_sha256=sha256(pptx),
                h_label=None, h_mm=None, labels=labels, gaps=gaps,
                contribution_checks=dict.fromkeys(CONTRIBUTION_CHECKS), open_must_ids=[],
                standard=trial(standard), compact=trial(compact))
    if scope == 'final':
        data["main_regions"] = stacked_regions(info) or {}
    if figure:
        if sample or scope == 'final':
            raise ValueError('A complete page reference is for local pages without an ordinary label')
        source = trial(figure)
        receipt = resolve_path(path, source['png']).parent / 'render_receipt.json'
        version = json.loads(receipt.read_text(encoding='utf-8-sig'))['version']
        data["h_reference"] = dict(mode="figure", version=version, **source)
    if sample:
        data["h_reference"] = dict(mode="sample", font=None, weight=None, **trial(sample))
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("x", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    return dest


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--run", type=Path, required=True)
    cli.add_argument("--artifact", choices=["a","b","c","d","final"], required=True)
    cli.add_argument("--author", required=True)
    cli.add_argument("--contributor", action="append", default=[])
    refs = cli.add_mutually_exclusive_group()
    refs.add_argument("--h-figure", nargs=2, metavar=("PPTX","PNG"),
                      help="Same-version full export when a local page has no ordinary label")
    refs.add_argument("--h-sample", nargs=2, metavar=("PPTX","PNG"),
                     help="Isolated reference glyph export, used only when ordinary labels are absent")
    for key in ["standard","compact"]:
        cli.add_argument("--"+key, nargs=2, metavar=("PPTX", "PNG"), required=True)
    args = cli.parse_args()
    print(prepare(args.run, args.artifact, args.author, args.standard, args.compact, args.contributor, args.h_sample, args.h_figure))
