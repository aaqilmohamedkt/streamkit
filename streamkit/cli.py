"""Command line interface for streamkit."""

from __future__ import annotations

import argparse
import json
import sys
from typing import List, Optional

from . import __version__
from .ingest import mask_ingest, parse_ingest
from .obs import brb_scene_collection
from .presets import check_ceiling, recommend_portrait_preset, recommend_preset


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="streamkit", description="Offline helpers for IRL streaming and OBS")
    parser.add_argument("--version", action="version", version=f"streamkit {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_parse = sub.add_parser("parse", help="validate an ingest URL and print its parts")
    p_parse.add_argument("url")

    p_mask = sub.add_parser("mask", help="mask the stream key or passphrase in an ingest URL")
    p_mask.add_argument("url")

    p_presets = sub.add_parser("presets", help="recommend bitrate settings for a resolution and fps")
    p_presets.add_argument("height", type=int)
    p_presets.add_argument("fps", type=int)
    p_presets.add_argument("--max-kbps", type=int, default=None)
    p_presets.add_argument("--portrait", action="store_true", help="recommend a vertical (portrait) preset; height is the long edge")

    p_brb = sub.add_parser("brb", help="generate a minimal OBS scene collection with a BRB scene")
    p_brb.add_argument("--text", default="Be right back")
    p_brb.add_argument("--image", default=None, help="path to an image shown in the BRB scene")
    p_brb.add_argument("--out", default=None, help="write JSON to this file instead of stdout")

    p_dash = sub.add_parser("dashboard", help="serve the local web dashboard")
    p_dash.add_argument("--host", default="127.0.0.1")
    p_dash.add_argument("--port", type=int, default=8765)
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "dashboard":
        from .server import main as serve_dashboard

        return serve_dashboard(["--host", args.host, "--port", str(args.port)])
    try:
        if args.command == "parse":
            print(json.dumps(parse_ingest(args.url).to_dict(), indent=2))
        elif args.command == "mask":
            print(mask_ingest(args.url))
        elif args.command == "presets":
            recommend = recommend_portrait_preset if args.portrait else recommend_preset
            preset = recommend(args.height, args.fps)
            out = {
                "name": preset.name,
                "width": preset.width,
                "height": preset.height,
                "fps": preset.fps,
                "video_kbps": preset.video_kbps,
                "audio_kbps": preset.audio_kbps,
                "total_kbps": preset.total_kbps,
                "warnings": check_ceiling(preset.total_kbps, args.max_kbps),
            }
            print(json.dumps(out, indent=2))
        elif args.command == "brb":
            collection = brb_scene_collection(text=args.text, image_path=args.image)
            data = json.dumps(collection, indent=2)
            if args.out:
                with open(args.out, "w", encoding="utf-8") as handle:
                    handle.write(data + "\n")
            else:
                print(data)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0
