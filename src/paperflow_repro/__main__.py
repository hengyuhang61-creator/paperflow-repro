"""Command-line entry point."""

import argparse
import json
import sys
from pathlib import Path

from . import __version__, load_manifest, validate_manifest


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate a research run manifest; no solver is launched.")
    parser.add_argument("--version", action="version", version=__version__)
    commands = parser.add_subparsers(dest="command", required=True)
    validate = commands.add_parser("validate", help="Check manifest fields and optional artifact hashes")
    validate.add_argument("manifest", type=Path)
    validate.add_argument("--check-artifacts", action="store_true", help="Verify files inside the manifest directory")
    args = parser.parse_args(argv)
    try:
        manifest = load_manifest(args.manifest)
        validate_manifest(manifest, artifact_root=args.manifest.parent if args.check_artifacts else None)
    except (ValueError, OSError) as error:
        print(json.dumps({"manifest_valid": False, "error": str(error)}), file=sys.stderr)
        return 1
    print(json.dumps({
        "manifest_valid": True,
        "artifacts_checked": args.check_artifacts,
        "run_id": manifest["run_id"],
        "declared_status": manifest["status"],
        "scientific_assessment_performed": False,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
