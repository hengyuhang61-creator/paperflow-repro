# PaperFlow Repro — Reproducible CFD-to-Model Research Workflows

> **Maintenance status: retired (2026-12-02).** This repository is retained as a historical prototype; no further independent development is planned. Active research execution and evidence-linked workflows continue in [Research Decision Engine](https://github.com/hengyuhang61-creator/research-decision-engine). Existing releases, source, and citations remain available. This notice does not imply feature-for-feature migration or GitHub archival.

A provenance-first foundation for recording CFD, reduced-order modeling, and
paper-to-result research workflows. **Early prototype: manifest validation
and local artifact integrity checks are the implemented scope.**

**Featured project: [cfd-profile-audit](https://github.com/hengyuhang61-creator/cfd-profile-audit)**

Audit CFD profile coverage, run an offline zero-error counterexample, and follow two NASA SWBLI teaching cases.

## What works today

- Installable Python package and `paperflow-repro` command (Python 3.10+).
- Run-manifest validation against a bundled JSON Schema, with explicit software versions.
- Optional SHA-256 verification of artifacts inside the manifest directory.
- Independent declarations for runtime, scientific validation, and paper reproduction.
- A completely synthetic fixture, unit tests, and Linux/Windows GitHub Actions.

This edition is a **reconstructed minimal first edition**. The earlier draft
archive and its source files could not be recovered from the accessible prior
conversation or local files. This code was newly authored and tested; the
earlier claim of four passing tests has not been independently verified.

## Install

From a source checkout:

```sh
git clone https://github.com/hengyuhang61-creator/paperflow-repro.git
cd paperflow-repro
python -m venv .venv
```

Activate the environment on Linux/macOS:

```sh
source .venv/bin/activate
```

Or in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Then install and run the example:

```sh
python -m pip install .
paperflow-repro validate examples/synthetic/run.json --check-artifacts
python -m unittest discover -s tests -v
```

If shell activation is unavailable, invoke the virtual environment's Python
directly and use `python -m paperflow_repro` in place of `paperflow-repro`.
No Fluent, MATLAB, API key, solver license, or private research asset is needed.
This is a GitHub source release; no PyPI publication is claimed.

## Interpret the result

The example returns `manifest_valid: true` and these **declared** statuses:

| Field | Example | Meaning |
| --- | --- | --- |
| `RUNTIME_SUCCESS` | `PASS` | The synthetic fixture was prepared successfully. |
| `SCIENTIFIC_VALIDATION` | `NOT_VALIDATED` | No physical or numerical validation is asserted. |
| `REPRODUCTION_STATUS` | `NOT_ATTEMPTED` | No paper result was reproduced. |

`manifest_valid` means the document meets the manifest contract. With
`--check-artifacts`, the referenced local bytes also match their recorded hashes.
Neither outcome proves a solver actually ran, that evidence is truthful, or
that scientific conclusions are valid. The command always reports
`scientific_assessment_performed: false`; it never upgrades a status.

Synthetic manifests must keep science `NOT_VALIDATED` and reproduction
`NOT_ATTEMPTED`. Research statuses are declarations requiring independent
review. Solver exit codes, falling residuals, file hashes, and passing software
tests alone are insufficient evidence of scientific validation.

## Manifest contract

See [the synthetic run](examples/synthetic/run.json) and the
[bundled schema](src/paperflow_repro/run.schema.json). Required fields are
`schema_version`, `run_id`, `case_kind`, `description`, `software`, `status`,
`artifacts`, and `limitations`. Unknown fields and duplicate JSON keys are rejected.

Artifact paths use relative, forward-slash paths under the manifest's directory.
Absolute paths, parent traversal, backslashes, and duplicate artifact paths are
rejected. Hash checking also rejects resolved paths outside that directory,
including escaping symbolic links. Validation reads files; it does not launch
commands, download resources, modify a solver, or certify publication rights.

Only check manifests and artifact directories that remain stable during the
check. This small validator is not a sandbox against concurrent filesystem
changes or a public-data scanner. `.gitignore` is an aid, not a substitute for
reviewing staged files and Git history before publishing.

## Limitations and roadmap

There is no solver adapter, automatic scientific audit, paper parser,
reduced-order model, coupling engine, or plugin runtime in this edition.
No real paper-level CFD result is distributed or validated here.

Planned modules, **not implemented**:

1. **CFD Conservation Audit** — synthetic steady/unsteady mass budgets first.
2. **Fluent Run Doctor** — read-only log/checkpoint diagnostics.
3. **Paper-to-Simulation Validator** — trace claims to conditions and evidence.

Future Fluent integration must pin and test a specific PyFluent/Fluent pair.
In the inspected upstream sources, PyFluent **0.37.0** includes Fluent 2024 R1
(`v241`), while **0.43.0** does not. This is source-level evidence, not a live
compatibility test. No PyFluent version is a dependency of this edition.
The old `ansys/pyfluent-examples` repository is archived; maintained examples
are in `ansys/pyfluent`. See the [bounded reference review](docs/REFERENCES.md).

## License and contributions

Project code and synthetic fixtures are MIT licensed. See [LICENSE](LICENSE)
and [third-party notices](THIRD_PARTY_NOTICES.md). This project is independent
of Ansys, NASA, and MathWorks and does not provide their proprietary software.

Contributions should include a reproducible synthetic fixture and a test for
the behavior changed. Do not submit credentials, private paths, production
logs, restricted papers/figures, Fluent case/data, ICEM projects, or Simulink
models without explicit rights review. Keep scientific claims bounded by evidence.

## Independent contribution to CFD profile validation

The independently published [cfd-vv-suite 1-D coverage patch](external-contributions/cfd-vv-suite-profile-coverage/README.md) addresses out-of-support endpoint clamping and misleading full-profile PASS results when a numerical velocity profile is truncated. This is a **public reviewable patch, not an upstream pull request or a merged fix**. Original upstream sources remain separately licensed and attributed.
