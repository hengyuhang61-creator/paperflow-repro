# Bounded upstream review

Inspected on 2026-10-22 through the GitHub connector. This is an engineering
reference review, not runtime integration or a scientific endorsement.
No upstream code or research assets are included in this repository.

## Ansys PyFluent (MIT)

- Repository metadata: active, default branch `main`.
- Releases collection: `v0.43.0` and `v0.44.dev0` were inspected as release
  metadata. Development and stable releases were kept distinct.
- [README at v0.43.0](https://github.com/ansys/pyfluent/blob/v0.43.0/README.rst):
  states pre-2024 R2 versions were supported by 0.37 and earlier; the current
  support list has specific service-pack requirements.
- Version enumeration source at
  [v0.37.0](https://github.com/ansys/pyfluent/blob/v0.37.0/src/ansys/fluent/core/utils/fluent_version.py)
  includes `v241 = "24.1.0"`; the same source at
  [v0.43.0](https://github.com/ansys/pyfluent/blob/v0.43.0/src/ansys/fluent/core/utils/fluent_version.py)
  has minimum enum member `v242` and installation discovery iterates supported members.
- [Issue 5038 and maintainer comment](https://github.com/ansys/pyfluent/issues/5038):
  reports missing `AWP_ROOT241` discovery in 0.38.1; maintainer directs older
  Fluent users to an earlier PyFluent version. A path override is not proof of support.
- [Issue 5513](https://github.com/ansys/pyfluent/issues/5513): reports a
  0.43.0/Fluent 2027 R1 Linux VDI launch problem; this is an issue report,
  not a reproduced fault in this project.
- [Transient nozzle source](https://github.com/ansys/pyfluent/blob/v0.43.0/examples/00-fluent/transient_compressible_nozzle_workflow.py):
  inspected explicit meshing, boundary settings, report definitions, steady
  initialization and transient controls. Named report outputs and explicit
  versions are useful provenance requirements. Its physical claims were not audited.

Conclusion: record exact package and solver versions; do not claim all
PyFluent versions are incompatible with Fluent 2024 R1. No solver was launched
and no package/solver combination was validated during this release task.

## Ansys PyFluent Examples (MIT)

- Repository metadata reports `archived: true`; README marks it deprecated.
- [Issue 115](https://github.com/ansys/pyfluent-examples/issues/115) states
  maintenance ended on 2025-06-13 and examples moved into
  [PyFluent's examples directory](https://github.com/ansys/pyfluent/tree/main/examples/00-fluent).
- [Ablation example source](https://github.com/ansys/pyfluent-examples/blob/main/examples/00-released_examples/00-ablation.py):
  inspected external mesh download, session launch, solver settings, report
  files, explicit transient steps and checkpoint writes. These dependencies
  make it unsuitable as a license-free unit-test fixture for this edition.
- Releases API returned an empty list. No upstream binary or solver case was downloaded.

## NASA T-MATS (Apache-2.0)

- Read README, repository layout, latest returned release metadata
  [v1.3.3](https://github.com/nasa/T-MATS/releases/tag/v1.3.3), and
  [installer source](https://github.com/nasa/T-MATS/blob/master/Trunk/Install_TMATS.m).
- The installer offers temporary/permanent MATLAB paths and MEX compilation;
  source installation and a tested release are different environments.
- [Issue 113](https://github.com/nasa/T-MATS/issues/113) reports a missing
  `GasTurbine_Dyn_Template.mdl` in an example setup. Artifact completeness must
  be checked, not inferred from successful package installation.
- [PR 114](https://github.com/nasa/T-MATS/pull/114) describes thermal-effects
  additions tested in MATLAB R2024b; it is a proposed change, not evidence
  that the v1.3.3 release includes them.
- Library/MEX file listings were inspected. Simulink binaries were not opened;
  thermodynamic C kernels were not audited; MATLAB/MEX compilation was not run.

## Scope and rights

Only the three requested projects were reviewed. Their entire histories,
issue collections, release assets and numerical methods were not audited.
No additional framework was introduced. Project code and synthetic data in
this edition were newly authored; reference implementations were not copied.
The runtime `jsonschema` dependency is separately installed, not vendored.
