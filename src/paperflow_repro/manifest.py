"""Validate declarations and optionally verify local artifact hashes.

No solver, shell command, remote URL, or manifest-supplied code is executed.
"""

import hashlib
import json
from importlib.resources import files
from pathlib import Path

from jsonschema import Draft202012Validator


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_constant(value):
    raise ValueError(f"Non-standard JSON constant: {value}")


def load_manifest(path):
    """Read strict UTF-8 JSON, rejecting duplicate keys and NaN/Infinity."""
    return json.loads(
        Path(path).read_text(encoding="utf-8"),
        object_pairs_hook=_unique_object,
        parse_constant=_reject_constant,
    )


def validate_manifest(manifest, *, artifact_root=None):
    """Return the manifest after validation, or raise ValueError/OSError.

    If artifact_root is supplied, every artifact must resolve to a regular
    file inside that directory and match its SHA-256. Statuses remain user
    declarations; this function does not certify any scientific conclusion.
    """
    schema = json.loads(files("paperflow_repro").joinpath("run.schema.json").read_text(encoding="utf-8"))
    error = next(Draft202012Validator(schema).iter_errors(manifest), None)
    if error:
        location = "/".join(str(part) for part in error.absolute_path) or "<root>"
        raise ValueError(f"{location}: {error.message}")

    seen = set()
    root = Path(artifact_root).resolve(strict=True) if artifact_root is not None else None
    for artifact in manifest["artifacts"]:
        relative = artifact["path"]
        if any(part in (".", "..") for part in relative.split("/")):
            raise ValueError(f"Unsafe artifact path: {relative}")
        if relative in seen:
            raise ValueError(f"Duplicate artifact path: {relative}")
        seen.add(relative)
        if root is not None:
            target = (root / relative).resolve(strict=True)
            if not target.is_relative_to(root) or not target.is_file():
                raise ValueError(f"Artifact is not a file within the manifest directory: {relative}")
            digest = hashlib.sha256()
            with target.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            if digest.hexdigest() != artifact["sha256"]:
                raise ValueError(f"SHA-256 mismatch: {relative}")
    return manifest
