#!/usr/bin/env python3
"""Render the exact saved PPTX with installed Microsoft PowerPoint, without editing it.

Run mode::
    python scripts/render_pptx.py --run runs/example/run.json --artifact a
    python scripts/render_pptx.py --run runs/example/run.json --artifact final --width-px 2000

Standalone mode::
    python scripts/render_pptx.py --pptx saved.pptx --out-dir proof/v1 --version v1 \
        --artifact-id final --source paper.pdf --caption caption.txt --paper-width-px 680

600 DPI PNG is the default. PDF is produced only with --pdf. Existing generated
files require --force. The wrapper uses standard-library Python and a hidden
PowerShell process; Microsoft PowerPoint must already be installed on Windows.
It changes only preview_paths and render_receipt_path in a run artifact. A render
receipt is evidence of rendering, never a review or user approval.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET


class RenderError(Exception):
    """An actionable rendering failure."""


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8-sig") as stream:
        value = json.load(stream)
    if not isinstance(value, dict):
        raise RenderError(f"Expected a JSON object: {path}")
    return value


def save_json(path: Path, value: dict) -> None:
    """Replace a JSON document atomically in its existing directory."""
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                         dir=path.parent, prefix=f".{path.name}.",
                                         suffix=".tmp", delete=False) as stream:
            temporary = Path(stream.name)
            json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def resolve_path(base: Path, value: str, label: str) -> Path:
    if not isinstance(value, str) or not value.strip():
        raise RenderError(f"{label} must be a nonempty path string.")
    path = Path(value).expanduser()
    return (path if path.is_absolute() else base / path).resolve()


def require_file(path: Path, label: str) -> Path:
    if not path.is_file():
        raise RenderError(f"{label} does not exist or is not a file: {path}")
    return path


def get_artifact(run: dict, artifact_id: str) -> dict:
    if artifact_id == "final":
        artifact = run.get("final")
    else:
        panels = run.get("panels")
        if not isinstance(panels, list):
            raise RenderError("run.panels must be a list of panel artifacts.")
        found = [entry for entry in panels if isinstance(entry, dict) and entry.get("id") == artifact_id]
        if len(found) != 1:
            raise RenderError(f"Expected exactly one panel artifact with id {artifact_id!r}.")
        artifact = found[0]
    if not isinstance(artifact, dict) or artifact.get("id") != artifact_id:
        raise RenderError(f"Missing or mismatched artifact {artifact_id!r}.")
    return artifact


def positive_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("must be a positive integer") from error
    if number <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def positive_float(value: str) -> float:
    try:
        number = float(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("must be a positive number") from error
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("must be a positive finite number")
    return number


def safe_component(value: str, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise RenderError(f"{label} must be a nonempty string.")
    component = re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip(". ")
    if not component:
        raise RenderError(f"{label} cannot be used as an output directory name.")
    return component


def inspect_saved_canvas(path: Path) -> dict:
    """Read physical dimensions and slide count from the saved ZIP, not a model."""
    try:
        with zipfile.ZipFile(path) as archive:
            root = ET.fromstring(archive.read("ppt/presentation.xml"))
        ns = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main"}
        size = root.find("p:sldSz", ns)
        ids = root.find("p:sldIdLst", ns)
        if size is None:
            raise RenderError("PPTX has no slide size in ppt/presentation.xml.")
        canvas = {"width_pt": int(size.attrib["cx"]) / 12700,
                  "height_pt": int(size.attrib["cy"]) / 12700,
                  "slide_count": len(ids) if ids is not None else 0}
    except (zipfile.BadZipFile, KeyError, ET.ParseError, ValueError) as error:
        raise RenderError(f"Cannot inspect saved PPTX {path}: {error}") from error
    if canvas["width_pt"] <= 0 or canvas["height_pt"] <= 0 or canvas["slide_count"] < 1:
        raise RenderError(f"PPTX has invalid canvas dimensions or no slides: {path}")
    return canvas


def check_canvas(actual: dict, expected: dict, label: str) -> None:
    if not isinstance(expected, dict):
        raise RenderError(f"{label} must be an object.")
    for key in ("width_pt", "height_pt"):
        value = expected.get(key)
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
            raise RenderError(f"{label}.{key} must be a positive finite number.")
        if abs(actual[key] - value) > 0.05:
            raise RenderError(f"Saved PPTX {key}={actual[key]:.6f} does not match {label}.{key}={value}.")
    count = expected.get("expected_slides")
    if isinstance(count, bool) or not isinstance(count, int) or count < 1:
        raise RenderError(f"{label}.expected_slides must be a positive integer.")
    if actual["slide_count"] != count:
        raise RenderError(f"Saved PPTX has {actual['slide_count']} slides; {label}.expected_slides is {count}.")


def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as stream:
        header = stream.read(24)
    if len(header) != 24 or header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise RenderError(f"PowerPoint did not produce a valid PNG header: {path}")
    width, height = struct.unpack(">II", header[16:24])
    if width < 1 or height < 1:
        raise RenderError(f"PowerPoint produced an empty PNG: {path}")
    return width, height


def powershell_executable(explicit: str | None = None) -> str:
    """Prefer the existing bundled PowerShell 7 before a Windows PS fallback.

    Windows PowerShell 5.1 can inherit incompatible PS7 module search paths from
    a host process. Selecting a fallback does not imply its COM export is tested.
    """
    if sys.platform != "win32":
        raise RenderError("Native saved-PPTX rendering requires Windows and installed Microsoft PowerPoint; no fallback renderer is substituted.")
    if explicit:
        candidate = Path(explicit).expanduser()
        if candidate.is_file():
            return str(candidate.resolve())
        executable = shutil.which(explicit)
        if executable:
            return executable
        raise RenderError(f"Explicit --powershell executable was not found: {explicit}")
    candidates = []
    dependencies = os.environ.get("FIGURE_RUNTIME_DEPENDENCIES")
    if dependencies:
        candidates.append(Path(dependencies).expanduser() / "native/powershell/pwsh.exe")
    # Bundled Python lives at <dependencies>/python/python.exe. Also support
    # another executable location below the same existing dependencies tree.
    for ancestor in list(Path(sys.executable).resolve().parents)[:4]:
        candidates.append(ancestor / "native/powershell/pwsh.exe")
    for candidate in candidates:
        if candidate.is_file():
            return str(candidate.resolve())
    executable = shutil.which("pwsh.exe") or shutil.which("pwsh")
    if executable:
        return executable
    executable = shutil.which("powershell.exe")
    if executable:
        return executable
    candidate = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32/WindowsPowerShell/v1.0/powershell.exe"
    if candidate.is_file():
        return str(candidate)
    raise RenderError("PowerShell was not found. Set FIGURE_RUNTIME_DEPENDENCIES or --powershell to an existing PowerShell installation; the renderer does not install dependencies.")


def render(args: argparse.Namespace) -> dict:
    run_path = None
    run = None
    if args.run:
        if args.artifact is None:
            raise RenderError("--artifact a|b|c|d|final is required with --run.")
        if args.version is not None or args.artifact_id is not None or args.source or args.caption is not None:
            raise RenderError("In --run mode, version, artifact id, sources and caption come from the artifact entry; do not pass standalone metadata flags.")
        run_path = require_file(Path(args.run).expanduser().resolve(), "Run JSON")
        run = read_json(run_path)
        artifact = get_artifact(run, args.artifact)
        artifact_id = artifact["id"]
        version = artifact.get("version")
        base = run_path.parent
        pptx = require_file(resolve_path(base, artifact.get("pptx_path"), "artifact.pptx_path"), "Saved PPTX")
        source_values = artifact.get("source_files", [])
        caption_value = artifact.get("caption_path")
        if args.out_dir:
            out_dir = Path(args.out_dir).expanduser().resolve()
        else:
            output_base = resolve_path(base, run.get("output_dir") or ".", "run.output_dir")
            out_dir = output_base / ("final" if artifact_id == "final" else "panels/" + artifact_id) / safe_component(version, "Artifact version") / "render"
    else:
        if args.artifact is not None:
            raise RenderError("--artifact is for --run mode; use --artifact-id for standalone mode.")
        if args.version is None or args.artifact_id is None or args.out_dir is None:
            raise RenderError("Standalone --pptx requires --out-dir, --version and --artifact-id.")
        base = Path.cwd()
        artifact_id = args.artifact_id
        version = args.version
        pptx = require_file(resolve_path(base, args.pptx, "--pptx"), "Saved PPTX")
        source_values = args.source
        caption_value = args.caption
        out_dir = Path(args.out_dir).expanduser().resolve()
    safe_component(artifact_id, "Artifact id")
    safe_component(version, "Artifact version")
    if pptx.suffix.lower() != ".pptx":
        raise RenderError(f"Input must be an already-saved .pptx file: {pptx}")
    if not isinstance(source_values, list):
        raise RenderError("artifact.source_files must be a list of path strings.")
    sources = [require_file(resolve_path(base, item, "Source path"), "Source file") for item in source_values]
    caption = require_file(resolve_path(base, caption_value, "Caption path"), "Caption") if caption_value else None
    before = {path: sha256(path) for path in dict.fromkeys([pptx, *sources, *([caption] if caption else [])])}
    saved_canvas = inspect_saved_canvas(pptx)
    if run is not None:
        check_canvas(saved_canvas, run.get("canvas"), "run.canvas")
    ps_executable = powershell_executable(args.powershell)
    ps_script = require_file(Path(__file__).with_suffix(".ps1"), "PowerPoint renderer script")
    out_dir = out_dir.resolve()
    receipt_path = out_dir / "render_receipt.json"
    object_path = out_dir / "powerpoint_objects.json"
    export_paths = []
    for slide in range(1, saved_canvas["slide_count"] + 1):
        export_paths.append(out_dir / f"slide_{slide:03d}.png")
        if args.paper_width_px is not None:
            export_paths.append(out_dir / f"slide_{slide:03d}_paper.png")
    pdf_path = out_dir / "render.pdf" if args.pdf else None
    generated = [*export_paths, object_path, receipt_path, *([pdf_path] if pdf_path else [])]
    protected = {pptx, *sources, *([caption] if caption else []), *([run_path] if run_path else [])}
    if any(path in protected for path in generated):
        raise RenderError("Output paths overlap an input, source, caption or run file. Choose another --out-dir.")
    for path in generated:
        if path.exists() and (not args.force or not path.is_file()):
            raise RenderError(f"Refusing to overwrite existing output: {path}. Choose a new --out-dir or pass --force to replace generated files.")
    out_dir.mkdir(parents=True, exist_ok=True)
    if args.force:
        for path in generated:
            if path.exists():
                path.unlink()  # Only explicitly enumerated renderer files; never recurse.
    with tempfile.TemporaryDirectory(prefix="pptx-native-render-") as temporary_dir:
        result_path = Path(temporary_dir) / "native_result.json"
        command = [ps_executable, "-NoProfile", "-NonInteractive", "-STA", "-ExecutionPolicy", "Bypass", "-File", str(ps_script),
                   "-InputPptx", str(pptx), "-OutputDir", str(out_dir), "-ReportPath", str(object_path), "-ResultPath", str(result_path)]
        if args.width_px is not None:
            command += ["-WidthPx", str(args.width_px)]
        else:
            command += ["-Dpi", str(args.dpi if args.dpi is not None else 600)]
        if args.paper_width_px is not None:
            command += ["-PaperWidthPx", str(args.paper_width_px)]
        if args.pdf:
            command += ["-ExportPdf"]
        startup = subprocess.STARTUPINFO()
        startup.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        startup.wShowWindow = subprocess.SW_HIDE
        try:
            process = subprocess.run(command, shell=False, capture_output=True, text=True,
                                     encoding="utf-8", errors="replace", timeout=args.timeout,
                                     startupinfo=startup, creationflags=subprocess.CREATE_NO_WINDOW)
        except subprocess.TimeoutExpired as error:
            detail = error.stderr or error.stdout or ""
            if isinstance(detail, bytes):
                detail = detail.decode("utf-8", errors="replace")
            detail = detail.strip()[-4000:]
            suffix = f"\nLast native diagnostics:\n{detail}" if detail else ""
            raise RenderError(f"PowerPoint export exceeded {args.timeout} seconds. The renderer subprocess was stopped; no receipt or approval was recorded.{suffix}") from error
        finally:
            changed = [str(path) for path, digest in before.items() if not path.is_file() or sha256(path) != digest]
            if changed:
                raise RenderError("Input/source/caption changed during rendering; no receipt is valid: " + ", ".join(changed))
        if process.returncode:
            detail = (process.stderr or process.stdout).strip()
            raise RenderError(f"Microsoft PowerPoint renderer failed using {ps_executable} (exit {process.returncode}).\n{detail}")
        native = read_json(require_file(result_path, "Native renderer result"))
    native_canvas = native.get("canvas", {})
    check_canvas(native_canvas, {**saved_canvas, "expected_slides": saved_canvas["slide_count"]}, "saved PPTX canvas")
    native_exports = native.get("exports")
    if not isinstance(native_exports, list) or len(native_exports) != len(export_paths):
        raise RenderError("Native renderer did not report every requested PNG; no receipt was recorded.")
    exports = []
    for index, item in enumerate(native_exports):
        path = require_file(Path(item["path"]).resolve(), "Exported PNG")
        if path != export_paths[index]:
            raise RenderError(f"Unexpected native export path: {path}")
        width, height = png_size(path)
        if width != item["width_px"] or height != item["height_px"]:
            raise RenderError(f"PNG dimensions {width}x{height} differ from the requested native export dimensions for {path}.")
        if abs(height - width * native_canvas["height_pt"] / native_canvas["width_pt"]) > 1:
            raise RenderError(f"PNG does not preserve the saved slide aspect: {path}")
        exports.append({"slide": item["slide"], "path": str(path), "sha256": sha256(path), "width_px": width, "height_px": height})
    require_file(object_path, "PowerPoint object report")
    objects = read_json(object_path)
    if objects.get("input", {}).get("sha256", "").lower() != before[pptx]:
        raise RenderError("Object report is not bound to the saved input PPTX hash.")
    pdf = None
    if pdf_path is not None:
        require_file(pdf_path, "Exported PDF")
        with pdf_path.open("rb") as stream:
            if stream.read(5) != b"%PDF-":
                raise RenderError(f"PowerPoint did not produce a valid PDF header: {pdf_path}")
        pdf = {"path": str(pdf_path), "sha256": sha256(pdf_path)}
    receipt = {"schema_version": 1, "artifact_id": artifact_id, "version": version,
               "input": {"path": str(pptx), "sha256": before[pptx]},
               "source_files": [{"path": str(path), "sha256": before[path]} for path in sources],
               "caption": {"path": str(caption), "sha256": before[caption]} if caption else None,
               "renderer": native["renderer"], "canvas": native_canvas, "exports": exports,
               "pdf": pdf, "object_report": {"path": str(object_path), "sha256": sha256(object_path)}}
    save_json(receipt_path, receipt)
    if run_path is not None:
        # Reload so concurrently recorded reviews/confirmations cannot be overwritten.
        latest = read_json(run_path)
        target = get_artifact(latest, artifact_id)
        if target.get("version") != version or resolve_path(run_path.parent, target.get("pptx_path"), "artifact.pptx_path") != pptx:
            raise RenderError(f"Run artifact changed during rendering. Receipt is saved at {receipt_path}, but run JSON was not updated.")
        def portable(path: Path) -> str:
            try:
                return Path(os.path.relpath(path, run_path.parent)).as_posix()
            except ValueError:
                return str(path)
        target["preview_paths"] = [portable(path) for path in export_paths]
        target["render_receipt_path"] = portable(receipt_path)
        save_json(run_path, latest)
    return {"receipt": str(receipt_path), "preview_paths": [str(path) for path in export_paths], "pdf": str(pdf_path) if pdf_path else None}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--run", help="Run JSON; all artifact paths are relative to its parent directory")
    mode.add_argument("--pptx", help="Standalone saved PPTX")
    parser.add_argument("--artifact", choices=("a", "b", "c", "d", "final"))
    parser.add_argument("--out-dir", help="Output directory (CLI paths are relative to current working directory)")
    resolution = parser.add_mutually_exclusive_group()
    resolution.add_argument("--width-px", type=positive_int, help="Main PNG width; height follows the saved slide aspect")
    resolution.add_argument("--dpi", type=positive_float, help="Main PNG DPI at saved physical size (default: 600)")
    parser.add_argument("--paper-width-px", type=positive_int, help="Also export a paper-size preview at this width in pixels")
    parser.add_argument("--pdf", action="store_true", help="Explicitly export a PDF in addition to PNGs")
    parser.add_argument("--force", action="store_true", help="Replace only this renderer's named output files")
    parser.add_argument("--powershell", help="Existing PowerShell executable override; otherwise prefer bundled PowerShell 7, then PATH pwsh, then Windows PowerShell")
    parser.add_argument("--timeout", type=positive_int, default=240, help="PowerPoint subprocess timeout in seconds (default: 240)")
    parser.add_argument("--version", help="Standalone artifact version")
    parser.add_argument("--artifact-id", help="Standalone artifact id")
    parser.add_argument("--source", action="append", default=[], help="Standalone source file path (repeatable)")
    parser.add_argument("--caption", help="Standalone caption file path")
    args = parser.parse_args()
    try:
        result = render(args)
    except (RenderError, OSError, ValueError, KeyError, TypeError) as error:
        print(f"render_pptx: ERROR: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())




