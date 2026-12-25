#!/usr/bin/env python3
r"""
Cyclops Hyperframe Render Gate & Contact-Sheet QA Guard

Enforces Ankit Sengupta's 2026-11-27 standing directive (matching C:\AI Video Editor\Refferences\sa1.jpg):
1. Pre-Execution Storyboard Contact-Sheet Gate:
   Before any full animation, compositing, video editing, or render/export, compile a complete
   storyboard from static artwork into both resized, edge-to-edge timestamped aspect-ratio sets.
   Do not run the animation/composition to create these storyboard frames. Stop for Ankit's
   explicit review and confirmation of both complete grids.
2. Contact-Sheet Ingestion Only:
   Any post-render QA or reference video inspection runs `storyboard_contact_sheet.py ingest`
   (never frame-by-frame ingestion).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List


LOCAL_CS_SCRIPT = Path(__file__).resolve().parent / "storyboard_contact_sheet.py"


def get_cs_script() -> Path:
    if LOCAL_CS_SCRIPT.exists():
        return LOCAL_CS_SCRIPT
    raise FileNotFoundError(f"Local storyboard_contact_sheet.py not found: {LOCAL_CS_SCRIPT}")


def run_cs(args: List[str]) -> Dict[str, Any]:
    cmd = [sys.executable, str(get_cs_script()), *args]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"storyboard_contact_sheet.py failed:\n{res.stderr or res.stdout}")
    try:
        return json.loads(res.stdout)
    except Exception:
        return {"raw_stdout": res.stdout.strip()}


def verify_storyboard_gate(
    manifest_path: Path,
    confirmed_by_ankit: bool,
    expected_composition: str | None = None,
    expected_project: Path | None = None,
) -> Dict[str, Any]:
    if not manifest_path.exists():
        raise PermissionError(
            f"BLOCKED BY STORYBOARD GATE: Manifest not found at {manifest_path}. "
            "Run `render_gate.py gate-remotion` or `render_gate.py gate-hyperframes` first and await Ankit's confirmation."
        )
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    aspect_sheets = manifest.get("aspect_sheets") or {}
    required_aspects = {"16:9", "9:16"}
    if set(aspect_sheets) != required_aspects or any(not aspect_sheets.get(aspect) for aspect in required_aspects):
        raise PermissionError(
            "BLOCKED BY STORYBOARD GATE: Complete 16:9 and 9:16 contact-sheet sets are both required."
        )
    sheets = manifest.get("sheets") or []
    aspect_sheet_paths = [path for aspect in required_aspects for path in aspect_sheets[aspect]]
    if not sheets or set(sheets) != set(aspect_sheet_paths) or not all(Path(s).exists() for s in sheets):
        raise PermissionError(
            f"BLOCKED BY STORYBOARD GATE: One or more storyboard contact sheet images are missing: {sheets}"
        )
    hashes = manifest.get("sheet_sha256") or {}
    if set(hashes) != set(sheets):
        raise PermissionError("BLOCKED BY STORYBOARD GATE: Contact-sheet integrity hashes are missing or incomplete.")
    for sheet in sheets:
        digest = hashlib.sha256(Path(sheet).read_bytes()).hexdigest()
        if digest != hashes[sheet]:
            raise PermissionError(
                f"BLOCKED BY STORYBOARD GATE: Contact sheet changed after approval; regenerate both grids and re-confirm: {sheet}"
            )
    if expected_composition:
        if not manifest.get("composition") or manifest["composition"] != expected_composition:
            raise PermissionError("BLOCKED BY STORYBOARD GATE: Approved storyboard does not match the target composition.")
    if expected_project:
        manifest_project = manifest.get("project")
        if not manifest_project or Path(manifest_project).resolve() != expected_project.resolve():
            raise PermissionError("BLOCKED BY STORYBOARD GATE: Approved storyboard does not match the target project.")
    status = manifest.get("gate_status", "AWAITING_OWNER_CONFIRMATION")
    if not confirmed_by_ankit or status != "CONFIRMED_BY_ANKIT":
        raise PermissionError(
            "BLOCKED BY STORYBOARD GATE: Storyboard contact sheet has NOT been confirmed by Ankit yet. "
            "Ankit must review both complete aspect-ratio grids and explicitly confirm. Then record "
            "gate_status=CONFIRMED_BY_ANKIT and pass --confirmed-by-ankit. The flag alone is insufficient."
        )
    return manifest


def cmd_gate_remotion(args: argparse.Namespace) -> int:
    cs_args = [
        "storyboard",
        "--frames-dir", str(Path(args.frames_dir).resolve()),
        "--manifest", str(Path(args.manifest).resolve()),
        "--fps", str(args.fps),
        "--out", str(Path(args.out).resolve()),
    ]
    manifest = run_cs(cs_args)
    manifest_path = Path(args.out).resolve().with_suffix(".json")
    manifest["project"] = str(Path(args.project).resolve())
    manifest["composition"] = args.composition
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps(manifest, indent=2))
    return 0


def cmd_gate_hyperframes(args: argparse.Namespace) -> int:
    cs_args = [
        "storyboard",
        "--frames-dir", str(Path(args.frames_dir).resolve()),
        "--fps", str(args.fps),
        "--out", str(Path(args.out).resolve()),
    ]
    if args.manifest:
        cs_args.extend(["--manifest", str(Path(args.manifest).resolve())])
    if args.beats:
        cs_args.extend(["--beats", args.beats])
    manifest = run_cs(cs_args)
    manifest_path = Path(args.out).resolve().with_suffix(".json")
    manifest["project"] = str(Path(args.project).resolve())
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps(manifest, indent=2))
    return 0


def cmd_check_approved(args: argparse.Namespace) -> int:
    manifest = verify_storyboard_gate(
        Path(args.storyboard_json).resolve(),
        args.confirmed_by_ankit,
        expected_composition=args.composition,
        expected_project=Path(args.project).resolve(),
    )
    print(json.dumps({
        "status": "APPROVED_STORYBOARD_VERIFIED",
        "project": manifest["project"],
        "composition": manifest.get("composition"),
        "storyboard_json": str(Path(args.storyboard_json).resolve()),
        "aspects": ["16:9", "9:16"],
    }, indent=2))
    return 0


def cmd_render_remotion(args: argparse.Namespace) -> int:
    proj_dir = Path(args.project).resolve()
    sb_json = Path(args.storyboard_json).resolve()
    verify_storyboard_gate(
        sb_json,
        args.confirmed_by_ankit,
        expected_composition=args.composition,
        expected_project=proj_dir,
    )

    out_video = Path(args.out).resolve()
    out_video.parent.mkdir(parents=True, exist_ok=True)
    npx_bin = "npx.cmd" if os.name == "nt" else "npx"
    cmd = [npx_bin, "remotion", "render", args.entry, args.composition, str(out_video)]
    if args.codec:
        cmd.extend(["--codec", args.codec])
    if args.props:
        cmd.extend(["--props", args.props])
    subprocess.run(cmd, cwd=str(proj_dir), check=True)

    qa_sheet = out_video.with_name(f"{out_video.stem}_qa_contact_sheet.jpg")
    qa_manifest = run_cs([
        "ingest",
        "--video", str(out_video),
        "--out", str(qa_sheet),
    ])
    print(json.dumps({
        "status": "RENDER_COMPLETE_WITH_CONTACT_SHEET_QA",
        "video": str(out_video),
        "storyboard_gate_json": str(sb_json),
        "qa_contact_sheet": qa_manifest,
    }, indent=2))
    return 0


def cmd_render_hyperframes(args: argparse.Namespace) -> int:
    proj_dir = Path(args.project).resolve()
    sb_json = Path(args.storyboard_json).resolve()
    verify_storyboard_gate(sb_json, args.confirmed_by_ankit, expected_project=proj_dir)

    out_video = Path(args.out).resolve()
    out_video.parent.mkdir(parents=True, exist_ok=True)
    hf_bin = "hyperframes.cmd" if os.name == "nt" else "hyperframes"
    cmd = [hf_bin, "render", "--format", args.format, "--out", str(out_video)]
    subprocess.run(cmd, cwd=str(proj_dir), check=True)

    qa_sheet = out_video.with_name(f"{out_video.stem}_qa_contact_sheet.jpg")
    qa_manifest = run_cs([
        "ingest",
        "--video", str(out_video),
        "--out", str(qa_sheet),
    ])
    print(json.dumps({
        "status": "RENDER_COMPLETE_WITH_CONTACT_SHEET_QA",
        "video": str(out_video),
        "storyboard_gate_json": str(sb_json),
        "qa_contact_sheet": qa_manifest,
    }, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Cyclops Hyperframe Pre-Execution Storyboard Gate & Render Guard")
    sub = p.add_subparsers(dest="command", required=True)

    gr = sub.add_parser("gate-remotion", help="Compile static storyboard artwork for a planned Remotion composition")
    gr.add_argument("--project", required=True)
    gr.add_argument("--composition", required=True)
    gr.add_argument("--frames-dir", required=True)
    gr.add_argument("--manifest", required=True)
    gr.add_argument("--fps", type=float, default=60.0)
    gr.add_argument("--out", required=True)

    gh = sub.add_parser("gate-hyperframes", help="Generate HyperFrames storyboard contact sheet from keyframe stills")
    gh.add_argument("--project", required=True)
    gh.add_argument("--frames-dir", required=True)
    gh.add_argument("--manifest", default=None)
    gh.add_argument("--beats", default=None)
    gh.add_argument("--fps", type=float, default=60.0)
    gh.add_argument("--out", required=True)

    ck = sub.add_parser("check-approved", help="Verify approval and integrity before animation, compositing, editing or rendering")
    ck.add_argument("--project", required=True)
    ck.add_argument("--composition", default=None)
    ck.add_argument("--storyboard-json", required=True)
    ck.add_argument("--confirmed-by-ankit", action="store_true")

    rr = sub.add_parser("render-remotion", help="Run gated Remotion render (requires confirmed storyboard) + QA contact sheet")
    rr.add_argument("--project", required=True)
    rr.add_argument("--entry", default="src/index.ts")
    rr.add_argument("--composition", required=True)
    rr.add_argument("--storyboard-json", required=True)
    rr.add_argument("--confirmed-by-ankit", action="store_true")
    rr.add_argument("--codec", default=None)
    rr.add_argument("--props", default=None)
    rr.add_argument("--out", required=True)

    rh = sub.add_parser("render-hyperframes", help="Run gated HyperFrames render (requires confirmed storyboard) + QA contact sheet")
    rh.add_argument("--project", required=True)
    rh.add_argument("--storyboard-json", required=True)
    rh.add_argument("--confirmed-by-ankit", action="store_true")
    rh.add_argument("--format", default="mp4")
    rh.add_argument("--out", required=True)

    return p


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "gate-remotion":
        return cmd_gate_remotion(args)
    if args.command == "gate-hyperframes":
        return cmd_gate_hyperframes(args)
    if args.command == "check-approved":
        return cmd_check_approved(args)
    if args.command == "render-remotion":
        return cmd_render_remotion(args)
    if args.command == "render-hyperframes":
        return cmd_render_hyperframes(args)
    return 1


if __name__ == "__main__":
    sys.exit(main())
