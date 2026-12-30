"""CLI tests for design/build checks. All fixtures are synthetic and disposable.

Run from the workflow root with python -B validation/test_drawing_policy.py -v.
No renderer, historical run, reviewer record or approval is used.
"""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from xml.sax.saxutils import escape
from zipfile import ZipFile, ZIP_DEFLATED


from contribution_fixture import bind

ROOT = Path(__file__).resolve().parents[1]
P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PACKAGE = "http://schemas.openxmlformats.org/package/2006"
WIDTH, HEIGHT = 504, 288
EMU = 12700
STEPS = ("Read context", "Select evidence")
DENSITY = dict(whitespace="The space above the gate separates the two branches",
               icon_size="The document identity is legible after shrinking",
               granularity="The selected subset is visible at the gate",
               compression="Moving the gate closer shortens the path",
               overcrowding="The port labels remain inside their own branches")
ASSEMBLY = dict(outer_margins="Top and bottom clear the title, side margins balanced",
                module_gaps="The gap between branches makes ownership clear",
                arrow_paths="The return path clears the input without a detour")


def groups(count):
    return [
        dict(condition=f"Split {i}", source=f"Table 1, row {i}", metric="Accuracy (%)",
             ours_mark=f"d_o{i}", baseline_mark=f"d_base{i}")
        for i in range(1, count + 1)
    ]


def write_pptx(path, aid="final", count=4, *, chart_size=(170, 100), omit=None,
               formula=None, icon_text=None, extra_shapes=()):
    """Minimal single-slide OOXML package with independent named shapes in points."""
    shapes = []

    def shape(name, x, y, w, h, label=None, geom="rect", color="327A88"):
        if name == omit or (aid != "final" and not name.startswith(aid + "_")):
            return
        fill = f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill>'
        body = ""
        if label is not None:
            fill = "<a:noFill/>"
            body = (
                '<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r>'
                '<a:rPr sz="700"><a:latin typeface="Arial"/></a:rPr>'
                f'<a:t>{escape(label)}</a:t></a:r></a:p></p:txBody>'
            )
        shapes.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{len(shapes)+2}" name="{name}"/>'
            '<p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm>'
            f'<a:off x="{x*EMU}" y="{y*EMU}"/><a:ext cx="{w*EMU}" cy="{h*EMU}"/>'
            f'</a:xfrm><a:prstGeom prst="{geom}"><a:avLst/></a:prstGeom>'
            f'{fill}<a:ln><a:noFill/></a:ln></p:spPr>{body}</p:sp>'
        )

    shape("a_label", 55, 32, 105, 15, "Source context")
    shape("c_label", 55, 162, 105, 15, "Evidence range")
    shape("a_input", 30, 30, 20, 22, geom="flowChartDocument")
    shape("b_icon", 280, 30, 26, 22, icon_text, geom="flowChartDocument")
    shape("b_read", 314, 30, 104, 18, STEPS[0])
    shape("b_select", 314, 55, 104, 18, STEPS[1])
    if formula:
        shape("b_math", 314, 80, 104, 18, formula)
    shape("c_scope", 30, 160, 20, 20, geom="ellipse")

    for args in extra_shapes:
        shape(*args)

    # The title and axis fix the comparison region, even when bar count changes.
    width, height = chart_size
    bottom = 154 + height - 1
    shape("d_title", 280, 154, 150, 16, "Accuracy (%)")
    shape("d_axis", 280, bottom, width, 1)
    for i in range(1, count + 1):
        left = 286 + 24 * (i - 1)
        shape(f"d_o{i}", left, bottom - (50+i), 8, 50+i)
        shape(f"d_base{i}", left+9, bottom - (40+i), 8, 40+i, color="848484")

    slide = (
        f'<p:sld xmlns:p="{P}" xmlns:a="{A}"><p:cSld><p:spTree>'
        '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        f'<p:grpSpPr/>{"".join(shapes)}</p:spTree></p:cSld></p:sld>'
    )
    path.with_suffix(".xml").write_text(slide, encoding="utf-8")
    with ZipFile(path, "w", ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml",
            f'<Types xmlns="{PACKAGE}/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>'
            '<Override PartName="/ppt/slides/slide1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
            '</Types>')
        archive.writestr("_rels/.rels",
            f'<Relationships xmlns="{PACKAGE}/relationships">'
            f'<Relationship Id="rId1" Type="{R}/officeDocument" Target="ppt/presentation.xml"/>'
            '</Relationships>')
        archive.writestr("ppt/presentation.xml",
            f'<p:presentation xmlns:p="{P}" xmlns:r="{R}">'
            '<p:sldIdLst><p:sldId id="256" r:id="rId1"/></p:sldIdLst>'
            f'<p:sldSz cx="{WIDTH*EMU}" cy="{HEIGHT*EMU}"/>'
            '<p:notesSz cx="6858000" cy="9144000"/></p:presentation>')
        archive.writestr("ppt/_rels/presentation.xml.rels",
            f'<Relationships xmlns="{PACKAGE}/relationships">'
            f'<Relationship Id="rId1" Type="{R}/slide" Target="slides/slide1.xml"/>'
            '</Relationships>')
        archive.writestr("ppt/slides/slide1.xml", slide)


def rewrite(path, before, after):
    with ZipFile(path) as z:
        data={k:z.read(k) for k in z.namelist()}
    key='ppt/slides/slide1.xml'
    assert before.encode() in data[key]
    data[key]=data[key].replace(before.encode(), after.encode())
    with ZipFile(path,'w',ZIP_DEFLATED) as z:
        for k,v in data.items():
            z.writestr(k,v)


def chart_fixture(path, title, sz=700, panel='b', autofit=False):
    chart_ns='http://schemas.openxmlformats.org/drawingml/2006/chart'
    frame=(f'<p:graphicFrame xmlns:c="{chart_ns}" xmlns:r="{R}"><p:nvGraphicFramePr>'
           f'<p:cNvPr id="901" name="{panel}_chart"/></p:nvGraphicFramePr><p:xfrm>'
           f'<a:off x="{290*EMU}" y="{165*EMU}"/><a:ext cx="{80*EMU}" cy="{30*EMU}"/></p:xfrm>'
           '<a:graphic><a:graphicData><c:chart r:id="rChart"/></a:graphicData></a:graphic>'
           '</p:graphicFrame>')
    rewrite(path,'</p:spTree>',frame+'</p:spTree>')
    fit='<a:normAutofit/>' if autofit else ''
    with ZipFile(path,'a') as z:
        z.writestr('ppt/slides/_rels/slide1.xml.rels',
            f'<Relationships xmlns="{PACKAGE}/relationships"><Relationship Id="rChart" '
            f'Type="{R}/chart" Target="../charts/chart1.xml"/></Relationships>')
        z.writestr('ppt/charts/chart1.xml',
            f'<c:chartSpace xmlns:c="{chart_ns}" xmlns:a="{A}"><c:chart><c:title>'
            f'<c:tx><c:rich><a:bodyPr>{fit}</a:bodyPr><a:p><a:r><a:rPr sz="{sz}"/>'
            f'<a:t>{escape(title)}</a:t></a:r></a:p></c:rich></c:tx></c:title>'
            '<c:plotArea><c:barChart><c:ser><c:val><c:numRef><c:f>Sheet1!$A$4</c:f>'
            '<c:numCache><c:pt idx="0"><c:v>12</c:v></c:pt></c:numCache>'
            '</c:numRef></c:val></c:ser></c:barChart></c:plotArea></c:chart></c:chartSpace>')


class DrawingPolicyTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory(prefix="drawing-policy-", dir=ROOT / "validation")
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.run_path = self.folder / "run.json"
        self.ref = self.folder / "before.pptx"
        self.report_number = 0
        (self.folder / "library").mkdir()
        (self.folder / "library/scheme.md").write_text("Paired bars", encoding="utf-8")
        rows = [f"Split {i} | {50+i} | {40+i}" for i in range(1, 7)]
        (self.folder / "draft.md").write_text(
            "Synthetic example, input and output. Retain selected records and discard the others.\n"
            "Synthetic Table 1. Accuracy (%)\nSplit | Ours | Baseline\n" + "\n".join(rows),
            encoding="utf-8")

        template = ROOT / "templates/run.template.json"
        self.config = json.loads(template.read_text(encoding="utf-8-sig"))
        self.config.update(library_path="library", stage="drawing")
        self.config["paper"].update(id="Synthetic", draft="draft.md")
        self.config["canvas"].update(width_pt=WIDTH, height_pt=HEIGHT,
                                     paper_width_mm=WIDTH * 25.4 / 72)
        # Unscaled 7 pt fixtures isolate non-font policy checks.
        self.default_style = self.config["style"]
        self.config["style"] = dict(font_family="Arial", min_font_pt=5, max_font_pt=8)
        self.config["framework"].update(category="A_system_overview", variant="Paired bars",
                                        scheme_paths=["scheme.md"])
        drawing = self.config["drawing"]
        for key,title in dict(a="Source context",b=STEPS[0],c="Evidence range",d="Accuracy (%)").items():
            drawing["text_plan"][key].update(role="Synthetic reader test", title=title, labels=[title],
                explanation="Explain the selected records", takeaway="Show what evidence remains",
                placement="Next to the target", source="Synthetic Table 1", paired=False,
                grouping="One group with direct labels and no shared input")
        drawing["method_steps"] = list(STEPS)
        drawing["icons"] = [dict(
            panel="b", object="b_icon", meaning="Input context document", origin="native",
            source="Original DrawingML flowChartDocument shape", license="Original test artwork",
            library_search="Synthetic library has only a bar scheme and no document icon.")]
        self.assertIsNone(drawing["performance"]["baseline"])
        drawing["performance"]["groups"] = groups(4)
        write_pptx(self.ref, count=3)
        bind(self.run_path, self.config, {'a': ['a_input'], 'b': ['b_icon']})
        self.save()
        result = self.cli("freeze_performance.py", "--baseline", self.ref)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.config = json.loads(self.run_path.read_text(encoding="utf-8-sig"))
        self.drawing = self.config["drawing"]
        self.performance = self.drawing["performance"]
        size = self.performance["baseline"]["size"]
        self.assertEqual((size["width_pt"], size["height_pt"]), (170, 100))
        for artifact in self.config["panels"] + [self.config["final"]]:
            self.assertEqual(artifact["user_confirmation"]["status"], "pending")

    def save(self):
        self.run_path.write_text(json.dumps(self.config), encoding="utf-8")

    def cli(self, script, *args):
        return subprocess.run(
            [sys.executable, "-B", "-X", "utf8", ROOT / "scripts" / script,
             "--run", self.run_path, *args],
            cwd=self.folder, capture_output=True, encoding="utf-8", timeout=30)

    def build(self, aid="final", **options):
        path = self.folder / f"{aid}.pptx"
        write_pptx(path, aid, len(self.performance["groups"]), **options)
        caption = self.folder / f"{aid}.md"
        caption.write_text("Synthetic accuracy across splits.", encoding="utf-8")
        artifacts = self.config["panels"] + [self.config["final"]]
        artifact = next(a for a in artifacts if a["id"] == aid)
        artifact.update(pptx_path=path.name, caption_path=caption.name,
                        source_files=[path.with_suffix(".xml").name])

    def check(self, stage, aid="final", *, failure=None, passes=()):
        self.save()
        self.report_number += 1
        report_path = self.folder / f"report-{self.report_number}.json"
        result = self.cli("check_figure.py", "--artifact", aid, "--stage", stage,
                          "--output", report_path)
        self.assertEqual(result.returncode, 1 if failure else 0, result.stdout + result.stderr)
        report = json.loads(report_path.read_text(encoding="utf-8-sig"))
        self.assertEqual(report["status"], "fail" if failure else "pass")
        self.assertEqual((report["artifact_id"], report["stage"]), (aid, stage))
        checks = {c["id"]: c["status"] for c in report["checks"]}
        for name in passes:
            self.assertEqual(checks.get(f"{aid}.{name}"), "pass", checks)
        if failure:
            self.assertEqual(checks.get(f"{aid}.{failure}"), "fail", report["checks"])

    def test_four_and_five_groups_at_design_and_build(self):
        for count in (4, 5):
            with self.subTest(count=count):
                self.performance["groups"] = groups(count)
                planned = ("policy.groups", "policy.icons", "policy.method")
                self.check("design", passes=planned)
                self.build()
                self.check("build", passes=planned + ("policy.bounds", "policy.text", "policy.scope"))

    def test_three_or_six_groups(self):
        for count in (3, 6):
            with self.subTest(count=count):
                self.performance["groups"] = groups(count)
                self.check("design", failure="policy.groups")
                self.build("d")
                self.check("build", "d", failure="policy.groups")

    def test_duplicate_condition_and_duplicate_mark(self):
        for field in ("condition", "ours_mark", "baseline_mark"):
            with self.subTest(field=field):
                entries = groups(4)
                entries[1][field] = entries[0][field]
                self.performance["groups"] = entries
                self.check("design", "d", failure="policy.groups")

    def test_missing_source_or_unresolved_evidence_shortfall(self):
        self.performance["groups"][0]["source"] = ""
        self.check("design", failure="policy.groups")
        self.performance["groups"] = groups(4)
        self.performance["shortfall"] = "Split 4 uses a different protocol"
        self.check("design", failure="policy.groups")

    def test_missing_baseline_mark_in_pptx(self):
        self.build("d", omit="d_base4")
        self.check("build", "d", failure="policy.groups")

    def test_growth_of_either_dimension_even_at_smaller_area(self):
        self.build("d")
        self.check("build", "d", passes=("policy.bounds", "policy.groups"))
        for size in ((180, 90), (160, 105)):
            with self.subTest(chart_size=size):
                self.build("d", chart_size=size)
                self.check("build", "d", failure="policy.bounds", passes=("bounds",))

    def test_changed_reference_even_with_identical_geometry(self):
        self.build()
        with ZipFile(self.ref, "a") as archive:
            archive.comment = b"Changed after freezing"
        self.check("build", failure="policy.bounds")

    def test_missing_and_edited_frozen_dimensions(self):
        self.performance["baseline"]["size"]["width_pt"] += 10
        self.check("design", failure="policy.bounds")
        self.performance["baseline"] = None
        self.check("design", failure="policy.bounds")

    def test_cannot_replace_a_frozen_reference(self):
        alternate = self.folder / "larger.pptx"
        write_pptx(alternate, chart_size=(200, 110))
        before = self.run_path.read_bytes()
        result = self.cli("freeze_performance.py", "--baseline", alternate)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("locked", json.loads(result.stdout)["error"].lower())
        self.assertEqual(self.run_path.read_bytes(), before)

    def test_missing_icon_record_or_library_search(self):
        del self.drawing["icons"][0]["library_search"]
        self.check("design", failure="policy.icons")
        self.drawing["icons"] = []
        self.check("design", failure="policy.icons")

    def test_missing_or_text_only_icon_in_pptx(self):
        self.build("b")
        self.check("build", "b", passes=("policy.icons", "policy.method"))
        self.build("b", omit="b_icon")
        self.check("build", "b", failure="policy.icons")
        self.build("b", icon_text="File")
        self.check("build", "b", failure="policy.icons")

    def test_formula_in_method_plan(self):
        self.drawing["method_steps"][1] = "y = f(x)"
        self.check("design", "b", failure="policy.method")

    def test_formula_added_only_to_actual_slide(self):
        self.build(formula="y = f(x)")
        self.check("build", failure="policy.method")

    def test_bitcomm_source_and_paper_sizes(self):
        self.config["style"] = self.default_style
        self.config["canvas"]["paper_width_mm"] *= 0.5
        for sz in (900, 999, 1000, 1001, 1002, 1110, 1358, 1359, 1600, 1601):
            with self.subTest(sz=sz):
                self.build("b")
                rewrite(self.folder / "b.pptx", 'sz="700"', f'sz="{sz}"')
                if 1000 <= sz <= 1600:
                    self.check("build", "b", passes=("source_font_range", "policy.text"))
                else:
                    self.check("build", "b", failure="effective_font_sizes", passes=("source_font_range",))
        self.config["canvas"]["paper_width_mm"] *= 0.9
        self.build("b")
        rewrite(self.folder / "b.pptx", 'sz="700"', 'sz="1002"')
        self.check("build", "b", failure="policy.text", passes=("source_font_range",))

    def test_printed_font_below_minimum_despite_valid_source_size(self):
        self.config["canvas"]["paper_width_mm"] *= 0.5
        # Scope to b so the scale change does not also invalidate d's locked canvas.
        self.build("b")
        self.check("build", "b", failure="policy.text", passes=("explicit_font_sizes",))

    def test_build_requires_sources_and_caption(self):
        self.build()
        for name, key in (("final.xml", "source.0"), ("final.md", "caption")):
            with self.subTest(missing=name):
                (self.folder / name).unlink()
                self.check("build", failure=key)
                self.build()


    def test_chart_title_formula_and_typography(self):
        for title,size,fit,error in [('Ranking',700,False,None),('L = exp(x)',700,False,'policy.method'),
                                     ('Ranking',350,False,'policy.text'),('Ranking',700,True,'policy.text')]:
            with self.subTest(title=title,size=size,autofit=fit):
                self.build()
                chart_fixture(self.folder/'final.pptx',title,size,autofit=fit)
                self.check('build',failure=error)

    def test_cached_chart_point_binding(self):
        self.build('d')
        chart_fixture(self.folder/'d.pptx','Performance',panel='d')
        self.performance['groups'][0]['ours_mark']='d_chart#0:0'
        self.check('build','d',passes=('policy.groups',))
        self.performance['groups'][0]['ours_mark']='d_chart#0:1'
        self.check('build','d',failure='policy.groups')

    def test_legacy_plan_does_not_bypass_new_rules(self):
        self.build()
        del self.config['drawing']
        self.check('build',failure='policy.groups')

    def test_non_method_math_does_not_trigger_method_gate(self):
        self.build()
        rewrite(self.folder/'final.pptx', 'Accuracy (%)', 'Gain = 2 pp')
        self.drawing["text_plan"]["d"].update(title="Gain = 2 pp",labels=["Gain"])
        self.check('build', passes=('policy.method',))

    def test_explicit_office_math_and_auto_shrink(self):
        self.build()
        rewrite(self.folder/'final.pptx','<a:t>Read context</a:t>',
                '<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"/>')
        self.check('build', failure='policy.method')
        self.build()
        rewrite(self.folder/'final.pptx', '<a:bodyPr/>',
                '<a:bodyPr><a:normAutofit fontScale="60000"/></a:bodyPr>')
        self.check('build',failure='policy.text')

    def test_additional_table_and_missing_panel_ownership(self):
        self.build()
        rewrite(self.folder/'final.pptx','<a:t>Accuracy (%)</a:t>', '<a:tbl/>')
        self.check('build',failure='policy.groups')
        self.build()
        rewrite(self.folder/'final.pptx','name="b_read"', 'name="unassigned"')
        self.check('build',failure='policy.scope')

    def test_library_asset_missing(self):
        self.drawing['icons'][0].update(origin='library', source='missing.svg')
        self.check('design', failure='policy.icons')

    def test_shortfall_affects_performance_and_final_but_not_unrelated_scope(self):
        self.performance['groups'] = groups(3)
        self.performance['shortfall'] = 'Only three splits in synthetic Table 1.'
        self.config['unresolved_issues']=[{'scope':'d','issue':'See performance.shortfall'}]
        self.check('design','d',failure='policy.groups')
        self.check('design','final',failure='policy.groups')
        self.check('design','b',passes=('policy.method','policy.icons'))

    def test_bound_source_and_icon_change_invalidates_only_dependent_review(self):
        self.build('b')
        asset=self.folder/'library'/'test.svg'
        asset.write_text('<svg xmlns="http://www.w3.org/2000/svg"><circle r="3"/></svg>',encoding='utf8')
        self.drawing['icons'][0].update(origin='library',source='test.svg')
        def get_digest():
            self.check('build','b')
            path=self.folder / f'report-{self.report_number}.json'
            return json.loads(path.read_text('utf8'))['policy_reviews']['b']['policy_sha256']
        original=get_digest()
        self.performance['groups'][0]['source']='Different source for d only'
        self.assertEqual(original,get_digest())
        asset.write_text(asset.read_text()+'\n',encoding='utf8')
        new=get_digest()
        self.assertNotEqual(original,new)
        src=self.folder/'b.xml'
        src.write_text(src.read_text()+'\n',encoding='utf8')
        self.assertNotEqual(new,get_digest())

    def test_review_gate_on_unexecuted_template(self):
        # All records stay marked as unexecuted. Never write any approval.
        self.build()
        self.save()
        report=self.folder / 'preflight.json'
        result=self.cli('check_figure.py','--artifact','final','--stage','build','--output',report)
        self.assertEqual(result.returncode,0,result.stdout)
        binding=json.loads(report.read_text('utf8'))['policy_reviews']['final']
        self.assertEqual(set(binding['required']), {'method','icons','text','performance'})
        self.assertEqual(set(binding['density_fields']), set(DENSITY) | set(ASSEMBLY))
        text=(ROOT/'templates/review.template.md').read_text('utf8')
        meta=json.loads(text.split('```json',1)[1].split('```',1)[0])
        self.assertEqual(set(meta['policy_checks']),set(binding['required']))
        self.assertIn('density', meta['blind_read'])
        self.assertIn('framework_review', meta['policy_checks']['text'])
        self.assertIn('visual_review', meta['policy_checks']['text'])
        self.assertEqual(set(meta['policy_checks']['text']['density_review']), set(binding['density_fields']))
        self.config['final']['review_report_path']='review.md'
        self.save()
        for state in ('missing','not_run','stale','changed-evidence'):
            with self.subTest(state=state):
                entry=dict(meta,preview_sha256s={},policy_sha256=binding['policy_sha256'])
                if state=='missing':
                    del entry['policy_checks']
                if state=='stale':
                    entry['policy_sha256']='0'*64
                if state=='changed-evidence':
                    self.performance['groups'][1]['source']='Alternative row'
                    self.save()
                (self.folder/'review.md').write_text('```json\n'+json.dumps(entry)+'\n```\n',encoding='utf8')
                for stage in ('review','delivery'):
                    answer=self.cli('check_figure.py','--artifact','final','--stage',stage,'--output',report)
                    self.assertEqual(answer.returncode,1,answer.stdout)
                    checks=json.loads(report.read_text('utf8'))['checks']
                    gate=next(c for c in checks if c['id']=='final.policy.review')
                    self.assertEqual(gate['status'],'fail')
                    if state in ('stale','changed-evidence'):
                        self.assertTrue(any('changed' in reason for reason in gate['evidence']))
                    elif state=='missing':
                        self.assertTrue(any('Missing' in reason for reason in gate['evidence']))
                    else:
                        self.assertTrue(any('current export' in reason for reason in gate['evidence']))

    def test_writing_plan(self):
        row=self.drawing["text_plan"]["b"]
        row.update(paired=True)
        self.check("design","b",failure="policy.text_plan")
        row.update(reference_limit="Weak transfer", proposed_advantage="Better coverage")
        self.check("design","b",passes=("policy.text_plan",))
        self.build()
        row["labels"]=["Absent label"]
        self.check("build",failure="policy.text_plan")
        row["labels"]=[STEPS[1]]
        self.check("build",passes=("policy.text_plan",))
        row["takeaway"]=None
        self.check("design",failure="policy.text_plan")
        self.check("design","a",passes=("policy.text_plan",))

    def test_title_and_labels_are_explicit_but_not_always_nonempty(self):
        plan = self.drawing['text_plan']['a']
        plan.update(title=None, parent_title='(i) Selection', labels=[],
                    grouping='Under (i) Selection, retained documents enter the right port',
                    placement='a_input is the retained document. Excluded documents remain on the left')
        self.check('design', 'a', passes=('policy.text_plan',))
        for key in ('title', 'labels', 'role', 'source', 'grouping', 'placement', 'parent_title'):
            with self.subTest(missing=key):
                value = plan.pop(key)
                self.check('design', 'a', failure='policy.text_plan')
                plan[key] = value
        for key, bad in [('title', ''), ('title', ' '), ('title', []), ('parent_title', None),
                         ('parent_title', ' '), ('labels', None), ('labels', ' '), ('labels', ['']),
                         ('labels', [' \t']), ('labels', [None]), ('labels', ['\u200b'])]:
            with self.subTest(key=key, bad=bad):
                good, plan[key] = plan[key], bad
                self.check('design', 'a', failure='policy.text_plan')
                plan[key] = good

    def test_visible_unknown_marker_is_not_missing_design_evidence(self):
        plan = self.drawing['text_plan']['a']
        plan['labels'] = ['?', 'N/A']
        self.check('design', 'a', passes=('policy.text_plan',))
        plan['source'] = '?'
        self.check('design', 'a', failure='policy.text_plan')

    def test_text_free_local_panel_needs_real_graphics_but_no_fictitious_font(self):
        row = self.drawing['text_plan']['a']
        row.update(title=None, parent_title='Selection', labels=[], submodules={'candidates': None},
                   placement='The document flows out toward the right',
                   grouping='Candidate documents are inside the shared Selection region')
        self.build('a', omit='a_label')
        self.check('build', 'a', passes=('policy.scope', 'policy.text', 'policy.text_plan'))
        report = json.loads((self.folder / f'report-{self.report_number}.json').read_text('utf8'))
        sizes = next(r['evidence'] for r in report['checks'] if r['id'] == 'a.effective_font_sizes')
        self.assertFalse(sizes['applicable'])
        self.assertIsNone(sizes['minimum_pt'])
        self.assertIsNone(sizes['maximum_pt'])
        self.assertEqual(sizes['measured_runs'], 0)
        group = next(r for r in report['manual_checks'] if r['id'] == 'a.policy.grouping')
        self.assertEqual(group['evidence']['outcome_offsets'], [])
        self.assertIn('layout_geometry', group['evidence'])
        self.assertNotIn('layout_geometry', report['policy_reviews']['a'])
        self.build('a', omit='a_input')
        self.check('build', 'a', failure='policy.text_plan')
        self.build('a', omit='a_label')
        rewrite(self.folder/'a.pptx', '<a:srgbClr val="327A88"/>',
                '<a:srgbClr val="327A88"><a:alpha val="0"/></a:srgbClr>')
        self.check('build', 'a', failure='policy.text_plan')

    def test_text_free_object_report_and_verified_geometry_scale(self):
        """Exercise the reader of renderer metadata independently of live export."""
        sys.path.insert(0, str(ROOT/'scripts'))
        try:
            from check_figure import Checker
            from workflow_common import sha256
        finally:
            sys.path.pop(0)
        self.drawing['text_plan']['a'].update(title=None, parent_title='Selection', labels=[])
        self.build('a', omit='a_label')
        page = self.folder/'a.pptx'
        artifact = {'id': 'a'}
        check = Checker(self.config, self.run_path, 'a', 'draft')
        check.inspect(artifact, {'pptx': page})
        report = self.folder/'simulated-object-report.json'
        report.write_text(json.dumps(dict(input=dict(sha256=sha256(page)),
            canvas=dict(width_pt=WIDTH, height_pt=HEIGHT, slide_count=1),
            slides=[dict(shapes=[dict(name='a_input')])])), encoding='utf8')
        check.object_report(artifact, report, page)
        for suffix in ('explicit_font_sizes', 'effective_font_sizes', 'rendered_text_metrics'):
            entry = next(r for r in check.checks if r['id'] == 'a.' + suffix)
            self.assertEqual(entry['status'], 'pass', entry)
            self.assertFalse(entry['evidence']['applicable'])
        self.assertIsNone(entry['evidence']['minimum_pt'])
        self.assertIsNone(entry['evidence']['maximum_pt'])
        grouping = next(r['evidence'] for r in check.manual_checks if r['id'] == 'a.policy.grouping')
        self.assertIsNone(grouping['layout_geometry']['h_mm'])
        check.strict_evidence['a'] = dict(h_mm=1.25)  # Simulated, never a saved acceptance record.
        check.complete_geometry()
        self.assertEqual(grouping['layout_geometry']['h_mm'], 1.25)

    def test_shared_title_owner_once_at_assembly(self):
        plans = self.drawing['text_plan']
        for panel in ('a','c'):
            plans[panel].update(title=None, parent_title='(i) Selection', labels=[],
                                placement=panel+' object under the shared heading',
                                grouping='Selected objects linked to their destination')
        title = ('layout_title', 20, 3, 100, 14, '(i) Selection')
        self.build(extra_shapes=[title])
        self.check('build', passes=('policy.scope', 'policy.text_plan'))
        for shapes in [[], [title, ('a_title', 20, 145, 100, 14, '(i) Selection')],
                       [('b_title', *title[1:])], [('layout_title', 20, 3, 100, 14, '(ii) Selection')]]:
            with self.subTest(shapes=shapes):
                self.build(extra_shapes=shapes)
                self.check('build', failure='policy.text_plan')
        plans['a'].update(title='(i) Selection', parent_title=None)
        self.build(extra_shapes=[('a_title', *title[1:])])
        self.check('build', passes=('policy.text_plan',))
        plans['a']['title'] = 'selection'
        self.check('build', passes=('policy.text_plan',))

    def test_independent_title_legacy_numbering_and_ownership(self):
        row = self.drawing['text_plan']['a']
        row.pop('parent_title', None)
        self.build('a')
        self.check('build', 'a', passes=('policy.text_plan',))
        self.build('a', omit='a_label')
        self.check('build', 'a', failure='policy.text_plan')
        row['labels'] = []
        self.build(extra_shapes=[('layout_title', 5, 6, 128, 12, '(a) Source context')], omit='a_label')
        self.check('build', failure='policy.text_plan')
        self.build(extra_shapes=[('a_title', 5, 6, 128, 12, '(a) Source context')], omit='a_label')
        self.check('build', passes=('policy.text_plan',))
        row.update(title='Selection', labels=['Evidence range'])
        self.build(extra_shapes=[('a_title', 5, 6, 128, 12, '(a) Selection')])
        self.check('build', failure='policy.text_plan')  # Text exists only in c.
        row.update(title='SOURCE context', labels=['context'])
        self.build('a')
        self.check('build', 'a', passes=('policy.text_plan',))
        row.update(labels=['text'])
        self.check('build', 'a', failure='policy.text_plan')  # Word fragment in "context".

    def test_fake_or_hidden_text_does_not_bind_a_label(self):
        for before, after in [
                ('<a:rPr sz="700">','<a:rPr sz="700"><a:noFill/>'),
                ('<a:rPr sz="700">','<a:rPr sz="700"><a:solidFill><a:srgbClr val="181818">'
                 '<a:alpha val="0"/></a:srgbClr></a:solidFill>'),
                ('<a:p><a:r>', '<a:p><a:pPr><a:defRPr><a:solidFill><a:schemeClr val="tx1">'
                 '<a:alphaMod val="0%"/></a:schemeClr></a:solidFill></a:defRPr></a:pPr><a:r>'),
                ('<a:rPr sz="700">','<a:rPr sz="700"><a:gradFill><a:gsLst>'
                 '<a:gs pos="0"><a:srgbClr val="181818"><a:alpha val="0"/></a:srgbClr></a:gs>'
                 '<a:gs pos="100000"><a:srgbClr val="FFFFFF"><a:alpha val="0"/></a:srgbClr></a:gs>'
                 '</a:gsLst></a:gradFill>'),
                ('name="a_label"', 'name="a_label" hidden="1"'),
                (f'x="{55*EMU}"', f'x="{(WIDTH+10)*EMU}"'),
                (f'cx="{105*EMU}"', 'cx="0"')]:
            with self.subTest(replacement=after):
                self.build('a')
                rewrite(self.folder/'a.pptx', before, after)
                self.check('build','a',failure='policy.text_plan')
        for blank in ('    ', '\u200b', ''):
            with self.subTest(blank=blank):
                self.build('a',extra_shapes=[('a_slot',90,60,120,15,blank)])
                self.check('build','a',failure='policy.text')
        rewrite(self.folder/'a.pptx', 'name="a_slot"/><p:cNvSpPr/>',
                'name="a_slot"/><p:cNvSpPr txBox="1"/>')
        self.check('build','a',failure='policy.text')

    def test_reference_font_and_weight_keep_run_indices(self):
        sys.path.insert(0, str(ROOT/'scripts'))
        try:
            from workflow_common import inspect_pptx
        finally:
            sys.path.pop(0)
        self.build('a')
        path = self.folder/'a.pptx'
        run = inspect_pptx(path)['objects'][0]
        self.assertEqual((run['run_fonts'], run['run_bold']), (['Arial'], [None]))
        rewrite(path, '<a:p><a:r>', '<a:p><a:pPr><a:defRPr sz="720" b="1">'
                '<a:latin typeface="Cascadia"/></a:defRPr></a:pPr>'
                '<a:r><a:t>Inherited</a:t></a:r>'
                '<a:r><a:rPr b="0"><a:noFill/></a:rPr><a:t>Transparent</a:t></a:r>'
                '<a:r><a:rPr b="0"><a:latin typeface="+mn-lt"/></a:rPr><a:t>Theme</a:t></a:r><a:r>')
        run = inspect_pptx(path)['objects'][0]
        self.assertEqual(run['invisible_runs'], ['Transparent'])
        self.assertEqual(run['run_fonts'], ['Cascadia', None, 'Arial'])
        self.assertEqual(run['run_bold'], [True, False, True])
        self.assertEqual(run['run_sizes_pt'], [7.2, 7.2, 7.0])

    def test_no_icon_label_or_outcome_row_required(self):
        self.drawing['text_plan']['b'].update(
            paired=True, reference_limit='Two branches yield the same selection on this sample',
            proposed_advantage='No evidence of general superiority, only routing changes')
        self.build('b', extra_shapes=[('b_route_enclosure',270,21,190,60,None,'roundRect')])
        self.check('build','b',passes=('policy.icons','policy.text_plan'))
        report = json.loads((self.folder / f'report-{self.report_number}.json').read_text('utf8'))
        group = next(x for x in report['manual_checks'] if x['id']=='b.policy.grouping')
        self.assertEqual(group['evidence']['outcome_offsets'], [])
        self.drawing['icons'][0]['label'] = STEPS[0]
        rewrite(self.folder/'b.pptx', '<a:rPr sz="700">','<a:rPr sz="700"><a:noFill/>')
        self.check('build','b',failure='policy.icons')

    def test_edge_notes_and_direct_labels(self):
        frame = ("a_frame", 10, 14, 250, 106)
        title = ("a_caption", 16, 8, 92, 12, "(a) Task")
        for name, y, label in (("a_conditions", 8, "Direct Qwen3-32B · DEV step 128"),
                               ("a_conditions", 8, "Training-free · One call per request"),
                               ("a_detail_8", 8, "Qwen3 · DEV 128 · pp ↓"),
                               ("a_conditions", 8, "37.75 Mbit · Score ↑ Latency ↓"),
                               ("Panel_a_detail_3", 22, "Qwen3-8B")):
            with self.subTest(label=label):
                self.build(extra_shapes=[frame, title, (name, 125, y, 130, 12, label)])
                self.check("build", failure="policy.text")
        self.build("a", extra_shapes=[frame, title, ("a_conditions", 125, 8, 130, 12, "DEV step 128")])
        self.check("build", "a", failure="policy.text")
        self.build(extra_shapes=[frame, title, ("a_legend_1", 170, 22, 85, 12, "Qwen3-8B"),
                                 ("a_key_ref", 170, 98, 85, 12, "OtherModel-7B"),
                                 ("a_metric", 170, 45, 65, 12, "pp ↓"),
                                 ("a_operation", 160, 75, 95, 12, "Call model"),
                                 ("Panel_a_detail_3", 15, 98, 98, 12, "Select context")])
        self.check("build", passes=("policy.text",))
        report = json.loads((self.folder / f"report-{self.report_number}.json").read_text("utf8"))
        text = next(c for c in report["checks"] if c["id"] == "final.policy.text")
        self.assertEqual(text["evidence"]["edge_text_for_review"], ["Panel_a_detail_3"])
        self.build("a", extra_shapes=[("a_left_enclosure", *frame[1:]),
                                      ("a_detail", 15, 104, 85, 12, "Qwen3-8B")])
        self.check("build", "a", failure="policy.text")

    def test_blind_read_scope_and_disclosure(self):
        sys.path.insert(0,str(ROOT/"scripts"))
        try:
            from text_policy import check_reading
        finally:
            sys.path.pop(0)
        self.assertTrue(check_reading({},["first"]))
        item=dict(image_only=True,reader_id="synthetic-reader",first_response="Sample retelling",
                  panels={"first":"Document input"},differences="Only one input",
                  takeaway="Input is filtered",uncertainty="Filter type unclear")
        meta=dict(blind_read=item,source_check="Matches test input",text_action="Clarify filtering")
        self.assertTrue(any("edge_review" in e for e in check_reading(meta,["first"])))
        meta["policy_checks"] = {"text": {"edge_review": "Just a panel title above the document node."}}
        self.assertTrue(any("grouping_review" in e for e in check_reading(meta, ["first"])))
        meta["policy_checks"]["text"].update(grouping_review={"first": "One input and its attached label"},
                                            line_review=[])
        self.assertIn("blind_read.density", " ".join(check_reading(meta, ["first"])))
        for value in ("12.5%", "3 h", "通过", None):
            item["density"] = value
            self.assertIn("blind_read.density", " ".join(check_reading(meta, ["first"])))
        item["density"] = "The input takes more space than the selection mechanism"
        self.assertFalse(check_reading(meta,["first"]))
        self.assertTrue(check_reading(meta,["first","second"]))
        item["image_only"]=False
        self.assertTrue(check_reading(meta,["first"]))
        item["image_only"]=True
        meta["text_action"]=None
        self.assertTrue(check_reading(meta,["first"]))

    def test_group_plan_is_local_and_bound_to_review(self):
        row = self.drawing["text_plan"]["b"]
        row.pop("grouping")
        self.check("design", "b", failure="policy.text_plan")
        self.check("design", "a", passes=("policy.text_plan",))
        self.check("design", failure="policy.text_plan")
        row["grouping"] = "Framed input with the selected output under the source"
        self.build("b")
        self.check("build", "b", passes=("policy.text_plan",))
        def digest():
            path = self.folder / f"report-{self.report_number}.json"
            return json.loads(path.read_text('utf8'))['policy_reviews']['b']['policy_sha256']
        before = digest()
        row["grouping"] = "Input shared by matched routes with titles and short takeaways"
        self.check("build", "b", passes=("policy.text_plan",))
        self.assertNotEqual(digest(), before)

    def test_module_plan_and_local_icon_label(self):
        plan = self.drawing['text_plan']['b']
        plan['submodules'] = {'filter': STEPS[1], 'input': None}
        icon = self.drawing['icons'][0]
        icon['label'] = STEPS[0]
        self.build('b')
        self.check('build', 'b', passes=('policy.icons', 'policy.text_plan'))
        report = json.loads((self.folder/f'report-{self.report_number}.json').read_text('utf8'))
        modules = report['policy_reviews']['b']['module_captions']
        self.assertEqual(set(report['policy_reviews']['b']['density_fields']), set(DENSITY))
        self.assertEqual(modules, {'b': STEPS[0], 'b/filter': STEPS[1], 'b/input': None})
        icon['label'] = 'Missing label'
        self.check('build', 'b', failure='policy.icons')
        icon.pop('label')
        plan['submodules']['filter'] = 'Absent title'
        self.check('build', 'b', failure='policy.text_plan')
        plan['submodules'] = {'filter': 'Too\nmany lines'}
        self.check('design', 'b', failure='policy.text_plan')
        plan['submodules'] = {'a/b': None}
        self.check('design', 'b', failure='policy.text_plan')
        del plan['submodules']
        self.check('design', 'b', failure='policy.text_plan')
        self.check('design', 'a', passes=('policy.text_plan',))

    def test_caption_number_is_scientific_content_unless_explicit_numbering(self):
        self.drawing['text_plan']['b']['submodules'] = {'budget': '2 Shots'}
        for shown, mismatch in [('5 Shots', True), ('Shots', True), ('(b) 2 Shots', False),
                                ('1) 2 Shots', False), ('2 Shots', False)]:
            with self.subTest(shown=shown):
                self.build('b', extra_shapes=[('b_budget_title', 280, 90, 120, 16, shown)])
                self.check('build', 'b', failure='policy.text_plan' if mismatch else None)

    def test_caption_candidates_require_real_review(self):
        title = 'Identify and select relevant documents'
        self.drawing['text_plan']['b']['submodules'] = {'route': title}
        self.build('b', extra_shapes=[('b_route_title',280,90,204,16,'1. '+title)])
        self.check('build','b',passes=('policy.text_plan',))
        report = json.loads((self.folder/f'report-{self.report_number}.json').read_text('utf8'))
        prompt = next(c for c in report['manual_checks'] if c['id']=='b.policy.module_layout')
        self.assertEqual(prompt['status'], 'manual_required')
        self.assertEqual(prompt['evidence']['caption_candidates'],
                         [dict(module='b/route', title=title, suggested_words=3)])

    def test_performance_exemption_does_not_replace_semantic_icons(self):
        self.drawing['icons'][0].update(panel='d', object='d_axis')
        self.check('design', failure='policy.icons')
        self.drawing['icons'] = []
        self.check('design', 'b', failure='policy.icons')
        self.check('design', 'd', passes=('policy.groups',))

    def test_density_review_per_module_and_final_only(self):
        sys.path.insert(0, str(ROOT/'scripts'))
        try:
            from text_policy import check_module_review
        finally:
            sys.path.pop(0)
        modules = {'b': 'Compare', 'b/left': None, 'b/right': 'Reuse',
                   'd': 'Results', 'd/qa': 'QA'}
        rows = {key: dict(blank_pct=None if key.startswith('d') else 7,
                          observation='Synthetic margin check for '+key) for key in modules}
        checks = dict(text=dict(module_review=rows, density_review=DENSITY.copy(),
                                visual_review='Retained candidates replace the action label and unused row',
                                framework_review='Two routes share the same input in the synthetic plan'),
                      icons={})
        meta = {'policy_checks': checks}
        self.assertFalse(check_module_review(meta, modules, False))
        self.assertIn('figure_icon_led', ' '.join(check_module_review(meta, modules, True)))
        checks['icons']['figure_icon_led'] = True
        density = checks['text']['density_review']
        missing = ' '.join(check_module_review(meta, modules, True))
        for key in ASSEMBLY:
            self.assertIn('density_review.'+key, missing)
        density.update(ASSEMBLY)
        for key, value in density.items():
            with self.subTest(key=key):
                density[key] = 'pass'
                self.assertIn('density_review.'+key, ' '.join(check_module_review(meta, modules, True)))
                density[key] = value
        observations = checks['text']
        framework = observations.pop('framework_review')
        self.assertIn('framework_review', ' '.join(check_module_review(meta, modules, False)))
        observations['framework_review'] = framework
        visual = observations.pop('visual_review')
        for placeholder in [None, '布局已优化', '空间已充分利用。', '图标大小合理', '通过紧凑性检查', '12%',
                            '布局已优化，空间已充分利用。', 'Layout optimized. Looks good!']:
            observations['visual_review'] = placeholder
            self.assertIn('visual_review', ' '.join(check_module_review(meta, modules, False)))
        observations['visual_review'] = visual
        row = rows['b/right']
        row.pop('blank_pct')
        self.assertFalse(check_module_review(meta, modules, True))
        for v in (None, 0, 12.5, 12.6, 20, 100):
            row['blank_pct'] = v
            self.assertFalse(check_module_review(meta, modules, True))
        for v in (-1, 101, True, '9%', float('nan')):
            row['blank_pct'] = v
            self.assertTrue(check_module_review(meta, modules, True))
        row['blank_pct'] = 9
        row['observation'] = '9%'
        self.assertTrue(check_module_review(meta, modules, True))
        row['observation'] = 'Spacing keeps the two output labels distinct'
        rows['d/qa']['observation'] = 'ok'
        self.assertTrue(check_module_review(meta, modules, True))
        rows['d/qa']['observation'] = 'Ticks clear'
        rows.pop('b/left')
        self.assertTrue(check_module_review(meta, modules, True))

    def test_grouping_is_advisory_in_build_with_printed_distances(self):
        shapes = [("layout_midrule", 252, 20, 1, 240),
                  ("c_short_rule", 112, 195, 1, 18),
                  ("b_left_enclosure", 270, 21, 190, 60, None, "roundRect"),
                  ("b_left_outcome", 317, 84, 100, 16, "Selected items")]
        self.build(extra_shapes=shapes)
        self.check("build", passes=("policy.scope", "policy.text"))
        path = self.folder / f"report-{self.report_number}.json"
        report = json.loads(path.read_text("utf8"))
        prompt = next(x for x in report["manual_checks"] if x["id"] == "final.policy.grouping")
        self.assertEqual(prompt["status"], "manual_required")
        evidence = prompt["evidence"]
        candidates = evidence["divider_candidates"]
        ids = [item["id"] for item in candidates]
        self.assertEqual(ids, report["policy_reviews"]["final"]["divider_ids"])
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue({"c_short_rule", "layout_midrule"} <= {item["name"] for item in candidates})
        self.assertEqual(len(evidence["outcome_offsets"]), 1)
        pair = evidence["outcome_offsets"][0]
        self.assertEqual((pair["center_dx_pt"], pair["gap_below_pt"], pair["top_pt"]), (2, 3, 84))

    def test_grouping_review_covers_layout_and_each_candidate_once(self):
        sys.path.insert(0, str(ROOT/"scripts"))
        try:
            from text_policy import check_reading
        finally:
            sys.path.pop(0)
        scopes = list("abcd")
        retellings = {k: "Sample reading for "+k for k in scopes}
        data = dict(grouping_review=retellings.copy(), edge_review="Each heading is clear")
        meta = dict(blind_read=dict(image_only=True, reader_id="fixture", first_response="Synthetic",
                    differences="Branches diverge", takeaway="Different outputs",
                    uncertainty="Unclear ownership", panels=retellings, density="Return path overlaps title"),
                    policy_checks=dict(text=data), source_check="Test data", text_action="Reposition")
        def errors():
            return check_reading(meta, scopes, ["L001", "L002"])
        self.assertTrue(any("layout" in e for e in errors()))
        data["grouping_review"]["layout"] = "One shared input above the two separate enclosures"
        self.assertTrue(any("line_review" in e for e in errors()))
        for ids in ([], ["L001"], ["L002", "L002"], ["L001", "L003"], ["L001", "L002", "L003"]):
            data["line_review"] = [dict(ids=ids, reason="Reference axes")]
            self.assertTrue(errors(), ids)
        for placeholder in ("pass", "…", "__ACTUAL_LINE_FUNCTION_OR_ISSUE__"):
            data["line_review"] = [dict(ids=["L002", "L001"], reason=placeholder)]
            self.assertTrue(errors())
        data["line_review"][0]["reason"] = "The visible reference axes carry metric ticks"
        self.assertFalse(errors())
        self.assertTrue(check_reading(meta, scopes, []))
        data["line_review"] = []
        self.assertFalse(check_reading(meta, scopes, []))

    def test_framework_identity_binds_each_review(self):
        def digests():
            result = {}
            for aid in ('b', 'final'):
                self.check('design', aid)
                path = self.folder / f'report-{self.report_number}.json'
                report = json.loads(path.read_text('utf8'))
                prompt = next(c for c in report['manual_checks'] if c['id'] == 'framework.analysis')
                self.assertEqual(prompt['status'], 'manual_required')
                result[aid] = report['policy_reviews'][aid]['policy_sha256']
            return result
        before = digests()
        for key, value in [('variant', 'Parallel'), ('category', 'B_method_comparison')]:
            self.config['framework'][key] = value
            bind(self.run_path, self.config)
            after = digests()
            for aid in before:
                self.assertNotEqual(before[aid], after[aid], (key, aid))
            before = after

    def test_local_performance_review_tracks_only_affected_panels(self):
        def requirements(aid):
            self.check('design', aid)
            p = self.folder / f'report-{self.report_number}.json'
            return json.loads(p.read_text(encoding='utf-8-sig'))['policy_reviews'][aid]
        before = {a: requirements(a) for a in ('a', 'b', 'd', 'final')}
        self.performance['local_panels'] = ['a']
        after = {a: requirements(a) for a in before}
        self.assertNotIn('performance', before['a']['required'])
        self.assertIn('performance', after['a']['required'])
        self.assertEqual(after['a']['conditions'], [])
        self.assertEqual(len(after['final']['conditions']), 4)
        for scope in ('a', 'final'):
            self.assertNotEqual(after[scope]['policy_sha256'], before[scope]['policy_sha256'])
        for scope in ('b','d'):
            self.assertEqual(after[scope], before[scope])
        self.performance['local_panels'] = ['a', 'a']
        self.check('design', 'a', failure='policy.local_panels')

    def test_init_populates_empty_contract(self):
        path=self.folder/'new-run'
        result=subprocess.run([sys.executable,'-B',ROOT/'scripts/init_run.py',
            '--run-dir',path,'--paper',self.folder/'draft.md','--library',self.folder/'library',
            '--paper-id','synthetic','--width-pt',str(WIDTH),'--height-pt',str(HEIGHT)],
            capture_output=True,encoding='utf8',timeout=30)
        self.assertEqual(result.returncode,0,result.stderr)
        run=json.loads((path/'run.json').read_text('utf8'))
        self.assertEqual(run['style'], self.default_style)
        self.assertEqual(run['style']['font_sizes_pt']['caption'], 13.58)
        self.assertEqual(run['style']['min_font_pt'], 5)
        self.assertEqual(run['style']['max_font_pt'], 8)
        self.assertIsNone(run['canvas']['paper_width_mm'])
        self.assertEqual(run['drawing']['performance']['local_panels'], [])
        self.assertEqual(run['drawing']['contributions'], {})
        self.assertIsNone(run['framework']['selection_sha256'])
        self.assertIsNone(run['framework']['basis_sha256'])
        self.assertIn('Performance decisions by evidence question', (path/'design.md').read_text('utf8'))
        plan=run['drawing']
        self.assertEqual(plan['performance']['groups'],[])
        self.assertIsNone(plan['performance']['baseline'])
        self.assertFalse(plan['icons'])
        self.assertIn('freeze_performance.py',(path/'design.md').read_text('utf8'))
        self.assertIn('Titles and borders.',(path/'design.md').read_text('utf8'))
        self.assertIn('Visual groups.', (path/'design.md').read_text('utf8'))
        self.assertIn('Framework Selection Analysis', (path/'design.md').read_text('utf8'))
        self.assertIn('Compact Layout', (path/'design.md').read_text('utf8'))
        self.assertEqual([p["submodules"] for p in plan["text_plan"].values()], [{}]*4)
        for row in plan['text_plan'].values():
            self.assertIsNone(row['title'])
            self.assertIsNone(row['parent_title'])
            self.assertEqual(row['labels'], [])
        self.assertEqual([p["grouping"] for p in plan["text_plan"].values()], [None]*4)
        self.assertFalse(list(path.rglob('*.pptx')))

if __name__ == "__main__":
    unittest.main()
