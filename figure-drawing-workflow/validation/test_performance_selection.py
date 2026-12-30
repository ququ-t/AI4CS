"""Offline workflow checks. Run with python -B validation/test_performance_selection.py.

Only the workflow and its sibling framework library are read. Synthetic inputs
below are test fixtures, never paper results. A label-space estimate exercises the
decision path only. No PPTX export, scientific approval or visual review is claimed.
"""
import json
import re
import statistics
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path


WORKFLOW = Path(__file__).resolve().parents[1]


def read(path):
    return path.read_text(encoding="utf-8-sig")


class PerformanceSelection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entry = read(WORKFLOW / "AGENTS.md")
        cls.workflow = read(WORKFLOW / "workflow.md")
        cls.library = WORKFLOW.parent / "figure-framework-library-v2"
        home = read(cls.library / "index.html")
        link = re.search(r'href="([^"]*performance/index\.md)"', home)
        if not link:
            raise ValueError("Missing Performance link on library home page")
        index = cls.library / link[1]
        cls.base = index.parent
        cls.entry_md = read(index)
        cls.catalog = json.loads(read(cls.base / "index.json"))
        cls.shared = read(cls.base / cls.catalog["guide"])
        cls.pngs = set()

    def test_00_route(self):
        self.assertIn("(workflow.md)", self.entry)
        self.assertIn("library_path", self.workflow)
        for file in ("references/library-usage.md", "references/drawing-rules.md",
                     "templates/review.template.md", "templates/run.template.json"):
            self.assertIn(file, self.workflow)
            self.assertTrue(read(WORKFLOW / file).strip())
        for stage in [*range(11), "maintenance"]:
            self.assertEqual(self.workflow.count(f'id="performance-{stage}"'), 1)
        for token in ("68%", "5.88%", "1.25×", "4.8 pt", "104", "7∶3"):
            self.assertIn(token, self.workflow)
        for path in ("index.json", "query.py", self.catalog["guide"]):
            self.assertIn(path, self.entry_md)
        self.assertEqual(len(self.catalog["intents"]), 14)
        groups = {g["id"]: g["ids"] for g in self.catalog["groups"]}
        self.assertEqual(set(groups), set(range(1, 9)) | {"supplement"})
        self.assertEqual(groups["supplement"], ["V01", "V02", "V03", "V04"])
        self.assertEqual(len(self.catalog["charts"] + self.catalog["variants"]), 52)
        self.assertEqual(self.catalog["selection_policy"]["weights"], {"common": 7, "less_common": 3})

    def test_00_stage_and_review_bindings(self):
        review = read(WORKFLOW / 'templates/review.template.md')
        usage = read(WORKFLOW / 'references/library-usage.md')
        geometry = read(WORKFLOW / 'references/drawing-rules.md')
        for name, doc in [('performance-access', usage), ('performance-maintenance', usage),
                          ('performance-geometry', geometry)]:
            self.assertEqual(doc.count(f'id="{name}"'), 1)
            self.assertIn('#' + name + ')', self.workflow)
        for i in range(1, 11):
            self.assertIn(f'../workflow.md#performance-{i})', review)
        for token in ('local_panels', 'conditions', '4.8 pt', 'not_run', 'pending', '7∶3'):
            self.assertIn(token, review)
        stages = re.split(r'<a id="performance-(?:[0-9]+|maintenance)"></a>', self.workflow)
        self.assertEqual(len(stages), 13)
        self.assertIn('104 个独立检索项', stages[-1])
        self.assertNotIn('104 个独立检索项', ''.join(stages[:-1]))
        for index, token in enumerate(('library_path', '5.88%', 'section_anchor', '两至三版',
                                        '5–8 pt', '25%', '第一遍', '板块', '4.8 pt', '终审', '交付')):
            self.assertIn(token, stages[index + 1])
        command = next(l for l in self.workflow.splitlines() if 'render_pptx.py --pptx $TrialPptx' in l)
        for flag in ('--out-dir', '--version', '--artifact-id', '--paper-width-px'):
            self.assertIn(flag, command)

    def query(self, *args):
        cmd = [sys.executable, "-B", "-X", "utf8", str(self.base / "query.py"), *args, "--json"]
        return json.loads(subprocess.check_output(cmd))

    def check_png(self, path):
        image = path.read_bytes()
        self.assertTrue(image.startswith(b"\x89PNG\r\n\x1a\n") and image[-8:-4] == b"IEND", str(path))
        self.pngs.add(path.resolve())

    def open_candidate(self, chart):
        self.assertIn(chart["guide_path"], self.entry_md)
        local = read(self.base / chart["guide_path"]).replace("](../../performance-chart-guidance.md#", "](#")
        anchor = f'id="{chart["section_anchor"]}"'
        self.assertIn(anchor, self.shared)
        self.assertIn(anchor, local)
        for text in (chart["required_data"], *chart["draw_steps"], chart["teaser"],
                     chart["experiment"], chart["check_or_switch"]):
            self.assertIn(text, local)
        for key in ("svg", "template"):
            svg = ET.parse(self.base / chart[key]).getroot()
            self.assertTrue(svg.get("viewBox") and svg.findall(".//{*}text"))
        root = self.base / chart["reference_root"]
        refs = read(root / "index.md")
        for location in ("teaser", "experiments"):
            strict = [r for r in chart["references"][location]["items"] if r["match"] == "strict"]
            self.assertEqual(len(strict), chart["strict_counts"][location])
            if not strict:
                self.assertEqual(location, "teaser")
                self.assertTrue(chart["recommended_examples"], chart["id"])
            for item in strict:
                self.assertEqual(item["page"] == 1, location == "teaser")
                self.assertIn(item["analysis"], refs)
                self.assertGreaterEqual(read(self.base / item["analysis_path"]).count("\n## "), 7)
                self.check_png(self.base / item["local_png"])
                for key, value in item.items():
                    if key != "local_png" and isinstance(value, str) and value.endswith(".png"):
                        self.check_png(root / value)
        for ref in chart["recommended_examples"]:
            for key in ("local_png", "context_path"):
                if key in ref:
                    self.check_png(self.base / ref[key])

    def compare(self, slot, intents, fields, labels, trials, expected, *, exclude=(), flags=(), seed=41):
        """Each trial is (ID, label columns, label rows, semantic reason to reject or '')."""
        module = self.catalog["submodules"][slot]
        self.assertIn(module["guide"], self.entry_md)
        self.assertIn("performance/", read(self.base / module["guide"]))
        found = {}
        for intent in intents:
            args = ["--intent", str(intent), "--slot", slot, "--fields", ",".join(fields.split()), *flags]
            for c in self.query(*args):
                self.assertIn(c["id"], module["charts"])
                self.assertIn(str(intent), c["intent_ids"])
                found[c["id"]] = c
        self.assertFalse(set(found).intersection(exclude), sorted(found))
        self.assertTrue(2 <= len(trials) <= 3)
        # One fixed budget for each simulation. Approximate 6 pt numeric labels,
        # 45 pt shared row heading and 20 pt for legend/units. No fit certification.
        width, height = 258, 100
        label_width = max(len(str(v)) for v in labels) * 6 * .6 + 2
        eligible, removed = [], {}
        for cid, cols, rows, reason in trials:
            self.assertIn(cid, found, f"{slot}: {cid} missing from {sorted(found)}")
            self.open_candidate(found[cid])
            if cols * label_width + 45 > width or rows * 8 + 20 > height:
                reason = reason or "label budget exceeded"
            if reason:
                removed[cid] = reason
            else:
                eligible.append(cid)
        self.assertTrue(eligible, removed)
        chosen = self.query("--eligible", ",".join(eligible), "--pick", "--seed", str(seed))
        self.assertEqual([c["id"] for c in chosen], [expected])
        print(self._testMethodName, slot, "candidates", sorted(found), "trials",
              [t[0] for t in trials], "excluded", removed, "selected", expected)

    def test_01_five_datasets(self):
        # Test only. Three methods, five matched datasets. Keep the regression.
        rows = [(68, 72, 71), (75, 74, 75), (82, 83, 81), (63, 63, 62), (88, 90, 89)]
        self.assertEqual([b-a for a, b, _ in rows], [4, -1, 1, 0, 2])
        self.assertEqual(round((72-68)/68*100, 2), 5.88)
        self.compare("B3", (1, 9), "method dataset condition metric unit score direction",
                     [f"{x:.1f}" for row in rows for x in row],
                     [("07", 5, 3, ""), ("01", 15, 1, ""), ("02", 1, 15, "")], "07",
                     exclude=("04", "08"), flags=("--datasets", "multi"))

    def test_02_backbones(self):
        # Synthetic 3 x 3 x 5 matrix. Vary the baseline within each pair and
        # include regressions, ties and improvements in units of 10^-4.
        matrix = {}
        for backbone in range(3):
            for dataset in range(3):
                baseline = 500 + 35 * backbone + 12 * dataset
                offsets = {"STL": 0, "A": -3 - dataset, "B": backbone - dataset,
                           "C": 2 + backbone, "D": 8 + backbone + dataset}
                for method, delta in offsets.items():
                    matrix[backbone, dataset, method] = Decimal(baseline + delta) / 10000
        self.assertEqual([len({k[i] for k in matrix}) for i in range(3)], [3, 3, 5])
        self.assertEqual(len(matrix), 45)
        self.assertGreaterEqual(min(matrix.values()), 0)
        # Fixed comparator within each backbone/benchmark, never a cross-backbone maximum.
        deltas = [v - matrix[backbone, dataset, "STL"]
                  for (backbone, dataset, method), v in matrix.items() if method != "STL"]
        self.assertEqual(len(deltas), 36)
        self.assertEqual(deltas.count(0), 3)
        self.assertLess(min(deltas), 0)
        self.assertGreater(max(deltas), 0)
        # Four competitors x three benchmarks x three backbones, delta in 10^-4 units.
        self.compare("A4", (9,), "method dataset metric score unit reference configuration delta "
                     "row_category column_category magnitude", [f"{x*10000:+.0f}" for x in deltas],
                     [("08", 9, 4, ""), ("07", 9, 5, "raw cells require 36 subtractions"),
                      ("09", 9, 5, "raw area alone cannot show signed differences")], "08",
                     flags=("--datasets", "multi", "--backbones", "multi"))

    def test_03_tradeoff(self):
        # Accuracy %, rate /s, latency ms and memory GB for the very same configuration.
        rows = [(84, 215, 7, 2), (87, 170, 8, 3), (82, 192, 9, 4), (88, 130, 11, 5)]
        self.assertTrue(all(memory >= 0 for _, _, _, memory in rows))
        self.assertTrue(rows[0][0] > rows[2][0] and rows[0][2] < rows[2][2])
        self.assertEqual((100 / 80, 100 * (100-80) / 100), (1.25, 20))
        self.compare("A4", (2, 3), "method metric value unit direction configuration cost quality "
                     "cost_unit quality_unit x_value y_value size_value size_unit", sum(rows, ()),
                     [("13", 4, 4, ""), ("16", 4, 4, "two axes alone omit speed and memory"),
                      ("17", 4, 4, "three channels alone omit speed")], "13",
                     exclude=("14", "15", "18"), flags=("--metrics", "multi"))

    def test_04_equal_budget(self):
        # Two methods at one budget per pair. Unequal budgets must not be compared.
        budgets = [(10, 10), (20, 20), (30, 30), (40, 40), (50, 60)]
        pairs = [(68, 72), (80, 79), (81, 81), (86, 87), (91, 96)]
        retained = [p for (a, b), p in zip(budgets, pairs) if a == b]
        self.assertEqual([b-a for a, b in retained], [4, -1, 0, 1])
        self.compare("B3", (5, 6, 9), "condition pair_id score_ref score_new unit difference_rule "
                     "configuration dataset reference delta", ["+4 pp", "-1 pp", "0 pp"],
                     [("05", 3, 4, ""), ("03", 2, 4, ""), ("08", 4, 3, "")], "05")

    def test_05_ablation(self):
        # Each ablation is independent. There is no observed cumulative pathway.
        switches = [(1, 1, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
        self.assertEqual([sum(s) for s in switches], [3, 2, 2, 2])
        self.compare("C3", (5,), "condition method configuration component_flags score "
                     "evaluation_protocol score_ref score_new unit difference_rule", [80, 76, 77, 82],
                     [("19", 4, 4, ""), ("05", 2, 4, "delta alone hides switches"),
                      ("01", 4, 1, "plain bars hide switches")], "19", exclude=("20",))

    def test_06_sensitivity(self):
        # Ordered parameter, repeated runs per setting. No second parameter or training steps.
        runs = {1: [80, 82, 84], 2: [84, 84, 84], 4: [84, 87, 90], 8: [81, 83, 85]}
        self.assertEqual([statistics.stdev(x) for x in runs.values()], [2, 0, 3, 2])
        self.compare("(d)", (4, 7), "parameter_value controlled_conditions score run_id method value "
                     "condition estimate lower upper interval_type", [statistics.mean(r) for r in runs.values()],
                     [("21", 4, 3, ""), ("29", 3, 4, ""), ("25", 4, 3, "no explicit SD")],
                     "21", exclude=("22", "24"))

    def test_07_distribution_and_tail(self):
        times = [5, 8, 10, 10, 11, 15, 16, 18, 20, 22, 25, 100]
        self.assertEqual(statistics.median(times), 15.5)
        self.compare("D4", (7,), "run_id method value condition estimate lower upper interval_type "
                     "group q1 median q3 whiskers whisker_rule", times,
                     [("26", 3, 4, ""), ("25", 3, 4, ""), ("29", 3, 4, "no individual extremes")],
                     "26", exclude=("27", "28"))
        # The same observations support both tail directions. Equality stays on the ECDF side.
        self.assertEqual((sum(x <= 10 for x in times), sum(x > 10 for x in times)), (4, 8))
        self.compare("A4", (8,), "observations unit denominator timeout_rule percentile quantile_value",
                     times, [("32", 4, 3, ""), ("31", 4, 3, "requires 1-F for exceedance"),
                             ("33", 3, 4, "a few quantiles omit the requested threshold")], "32")
        sparse = self.query("--intent", "8", "--fields", "percentile,quantile_value,unit")
        self.assertEqual([c["id"] for c in sparse], ["33"])

    def test_08_scale(self):
        self.assertEqual(Decimal("6") * Decimal("0.80"), Decimal("4.8"))
        for scale, code in (("1", 0), ("0.8", 1)):
            command = [sys.executable, "-B", str(self.base / "verify.py"), "--id", "01",
                       "--width-pt", "207", "--scale", scale]
            result = subprocess.run(command, stdout=subprocess.PIPE, encoding="utf-8")
            self.assertEqual(result.returncode, code)
            self.assertIn("PASS" if code == 0 else "REFLOW REQUIRED", result.stdout)
            print("SVG", result.stdout.strip())

    @classmethod
    def tearDownClass(cls):
        print(len(cls.pngs), "distinct PNG files read. Label trials simulated only, PPTX rendering and review not run.")


if __name__ == "__main__":
    unittest.main(verbosity=2)
