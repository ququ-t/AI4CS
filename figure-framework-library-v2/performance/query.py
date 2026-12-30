"""Retrieve candidates from the local library. Uses Python 3.9+ and no network."""
from pathlib import Path
import argparse
import json
import random
import sys

ROOT = Path(__file__).resolve().parent


def options():
    p = argparse.ArgumentParser(description="先筛选图型，再对已核准的适用候选按组选择。")
    p.add_argument("term", nargs="?", default="", help="编号、图名、别名、字段或用途")
    p.add_argument("--intent", type=int, choices=range(1, 15))
    p.add_argument("--slot", help="A4 / B3 / C1 / C3 / D2 / D3 / D4 / (a) / (d)")
    p.add_argument("--source", choices=["teaser", "experiments", "appendix", "both"])
    p.add_argument("--match", choices=["strict", "related", "layout", "any"], default="strict")
    p.add_argument("--shape", choices=["wide", "compact", "square"])
    p.add_argument("--ratio", type=float, help="可用宽/高，只作初筛")
    p.add_argument("--data", help="数据组织标签，如 paired、grid、requests")
    p.add_argument("--metrics", choices=["single", "multi"])
    p.add_argument("--datasets", choices=["single", "multi"])
    p.add_argument("--backbones", choices=["single", "multi"])
    p.add_argument("--fields", help="逗号分隔，已映射为示意字段名。只返回字段齐全的候选")
    p.add_argument("--group", choices=["common", "less_common", "supplement"], help="按库内选用频率分组筛选")
    p.add_argument("--eligible", help="已核准的图型编号，按适配程度降序排列，用逗号分隔")
    p.add_argument("--pick", action="store_true", help="仅在 --eligible 列出的适配项中按组权重选一个")
    p.add_argument("--seed", type=int, help="复现同一轮 --pick，常规调用可省略")
    p.add_argument("--json", action="store_true", help="返回完整候选记录")
    args = p.parse_args()
    if args.pick and not args.eligible:
        p.error("--pick 要求先用 --eligible 给出已核对证据和版面的候选")
    if args.seed is not None and not args.pick:
        p.error("--seed 仅用于 --pick")
    if args.ratio is not None:
        if args.ratio <= 0 or args.shape:
            p.error("宽高比必须为正，与 --shape 二选一")
        args.shape = "wide" if args.ratio >= 1.8 else "compact" if args.ratio < 0.85 else "square"
    return args


def normalize(term):
    term = term.strip().upper()
    return "V" + term[1:].zfill(2) if term.startswith("V") else term.zfill(2)


def choose(candidates, weights, rng):
    """Select a group once, then its highest-ranked eligible chart."""
    if not candidates:
        raise ValueError("没有满足全部条件的适用候选")
    best = {}
    for chart in candidates:
        best.setdefault(chart["usage_group"], chart)
    if "supplement" in best:
        if len(best) > 1:
            raise ValueError("V01–V03 单独按需选择。请将它们与参与 7∶3 的编号分开传给 --eligible")
        return best["supplement"]
    if len(best) == 1:
        return next(iter(best.values()))
    ticket = rng.randrange(weights["common"] + weights["less_common"])
    return best["common" if ticket < weights["common"] else "less_common"]


def matches(chart, args):
    term = args.term.strip().casefold()
    if term.isdigit() or (term.startswith("v") and term[1:].isdigit()):
        if chart["id"] != normalize(term):
            return False
    elif term and term not in " ".join([chart["cn"], chart["en"], chart["pattern"],
                                        chart["use_when"], *chart["terms"], *chart["example_fields"],
                                        *chart["search_terms"]]).casefold():
        return False
    if args.intent and str(args.intent) not in chart["intent_ids"]:
        return False
    if args.group and chart["usage_group"] != args.group:
        return False
    if args.slot and args.slot.lower() not in [s.lower() for s in chart["submodules"]]:
        return False
    if args.data and args.data.casefold() not in chart["data_tags"]:
        return False
    if args.shape and args.shape not in chart["shapes"]:
        return False
    for key in ("metrics", "datasets", "backbones"):
        if getattr(args, key) and getattr(args, key) not in chart[key]:
            return False
    if args.fields:
        have = set(s.strip() for s in args.fields.split(","))
        if set(chart["example_fields"]) - have:
            return False
    if args.source:
        targets = ["teaser", "experiments"] if args.source == "both" else [args.source]
        for target in targets:
            refs = chart["references"].get(target, {}).get("items", [])
            if not any(args.match in ("any", item["match"]) for item in refs):
                return False
    return True


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    args = options()
    data = json.loads((ROOT / "index.json").read_text("utf-8"))
    charts = {c["id"]: c for c in data["charts"] + data["variants"]}
    if args.eligible is not None:
        ids = list(dict.fromkeys(normalize(i) for i in args.eligible.replace("，", ",").split(",")))
        unknown = [i for i in ids if i not in charts]
        if unknown:
            sys.exit("未知图型编号 " + ", ".join(unknown))
    else:
        ids = list(charts)
    selected = [charts[i] for i in ids if matches(charts[i], args)]
    if args.pick:
        try:
            selected = [choose(selected, data["selection_policy"]["weights"], random.Random(args.seed))]
        except ValueError as err:
            sys.exit(str(err))
    if args.json:
        print(json.dumps(selected, ensure_ascii=False, indent=2))
        return
    for chart in selected:
        print(chart["id"], chart["cn"], chart["en"], "·", chart["size"], "·", chart["usage_label"])
        print(" ", chart["required_data"])
        print(" ", chart["guide_path"], chart["template"])
        print("  严格匹配", chart["strict_counts"])
        for ref in chart.get("recommended_examples", []):
            if args.source in (None, "both", ref["source"]) and args.match in ("strict", "any"):
                print("  首选实例", ref["local_png"], ref["analysis_path"])
    if not selected:
        print("没有符合全部条件的条目。核对字段别名、分区和来源缺口，不能用缺失数据作图。")


if __name__ == "__main__":
    main()
