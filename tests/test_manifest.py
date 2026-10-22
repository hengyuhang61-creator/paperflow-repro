import copy
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from importlib.resources import files
from pathlib import Path

from jsonschema import Draft202012Validator

from paperflow_repro import load_manifest, validate_manifest


EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "synthetic" / "run.json"


class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.manifest = load_manifest(EXAMPLE)

    def test_example_schema_and_real_hash(self):
        schema = json.loads(files("paperflow_repro").joinpath("run.schema.json").read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(self.manifest)
        validate_manifest(self.manifest, artifact_root=EXAMPLE.parent)

    def test_runtime_success_does_not_promote_science(self):
        before = copy.deepcopy(self.manifest)
        validate_manifest(self.manifest)
        self.assertEqual(self.manifest, before)
        self.assertEqual(self.manifest["status"]["RUNTIME_SUCCESS"], "PASS")
        self.assertEqual(self.manifest["status"]["SCIENTIFIC_VALIDATION"], "NOT_VALIDATED")
        self.assertEqual(self.manifest["status"]["REPRODUCTION_STATUS"], "NOT_ATTEMPTED")

    def test_synthetic_cannot_claim_paper_validation(self):
        for key, value in (("SCIENTIFIC_VALIDATION", "VALIDATED"), ("REPRODUCTION_STATUS", "REPRODUCED")):
            with self.subTest(key=key):
                candidate = copy.deepcopy(self.manifest)
                candidate["status"][key] = value
                with self.assertRaises(ValueError):
                    validate_manifest(candidate)

    def test_required_fields_types_and_unknown_commands(self):
        for change in (lambda m: m.pop("status"), lambda m: m.update(command="echo should-never-run"),
                       lambda m: m.update(run_id=123), lambda m: m["status"].update(RUNTIME_SUCCESS="SUCCESS"),
                       lambda m: m.update(artifacts=[]), lambda m: m.update(schema_version="999")):
            candidate = copy.deepcopy(self.manifest)
            change(candidate)
            with self.assertRaises(ValueError):
                validate_manifest(candidate)

    def test_unsafe_paths_rejected_without_file_access(self):
        for unsafe in ("../outside.csv", "nested/../../outside.csv", "/tmp/data", "C:/data.csv",
                       "C:\\data.csv", "\\\\server\\share", "./file", "a//file", "a/./file", "a/..", "a/file:stream", "file\n"):
            with self.subTest(path=unsafe):
                candidate = copy.deepcopy(self.manifest)
                candidate["artifacts"][0]["path"] = unsafe
                with self.assertRaises(ValueError):
                    validate_manifest(candidate)

    def test_duplicate_artifacts_rejected(self):
        self.manifest["artifacts"].append(copy.deepcopy(self.manifest["artifacts"][0]))
        with self.assertRaisesRegex(ValueError, "Duplicate artifact"):
            validate_manifest(self.manifest)

    def test_missing_file_and_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(OSError):
                validate_manifest(self.manifest, artifact_root=directory)
            target = Path(directory) / self.manifest["artifacts"][0]["path"]
            target.write_text("tampered\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
                validate_manifest(self.manifest, artifact_root=directory)

    def test_directory_is_not_an_artifact(self):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / self.manifest["artifacts"][0]["path"]).mkdir()
            with self.assertRaisesRegex(ValueError, "not a file"):
                validate_manifest(self.manifest, artifact_root=directory)

    def test_binary_artifact_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            payload = bytes(range(256)) * 8193  # Exercise chunked hashing above 1 MiB.
            (Path(directory) / "fixture.bin").write_bytes(payload)
            self.manifest["artifacts"][0].update(path="fixture.bin", sha256=hashlib.sha256(payload).hexdigest())
            validate_manifest(self.manifest, artifact_root=directory)

    def test_strict_json_rejects_duplicates_and_nonfinite_constants(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "invalid.json"
            for text in ('{"run_id":"a","run_id":"b"}', '{"value":NaN}', '{"value":Infinity}', '{"value":-Infinity}'):
                target.write_text(text, encoding="utf-8")
                with self.assertRaises(ValueError):
                    load_manifest(target)

    def test_cli_success_outside_repository(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run([sys.executable, "-m", "paperflow_repro", "validate", str(EXAMPLE), "--check-artifacts"],
                                    cwd=directory, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertTrue(report["manifest_valid"])
        self.assertTrue(report["artifacts_checked"])
        self.assertFalse(report["scientific_assessment_performed"])

    def test_cli_invalid_and_missing_inputs_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "invalid.json"
            target.write_text("{}", encoding="utf-8")
            for path in (target, Path(directory) / "missing.json"):
                result = subprocess.run([sys.executable, "-m", "paperflow_repro", "validate", str(path)],
                                        cwd=directory, capture_output=True, text=True)
                self.assertEqual(result.returncode, 1)
                self.assertFalse(json.loads(result.stderr)["manifest_valid"])
                self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
