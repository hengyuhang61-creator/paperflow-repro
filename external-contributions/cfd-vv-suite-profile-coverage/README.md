# CFD profile-coverage validation patch (upstream candidate)

**Status: public patch, not submitted or merged upstream.** This is an independent, testable proposed fix for [vvp-cfd/cfd-vv-suite](https://github.com/vvp-cfd/cfd-vv-suite) based on upstream commit `d428d076fad18b486947deb341bcf51773ecc24f`.

## Problem

In the baseline `tools/cfdvv/compare.py`, an unmatched one-dimensional result profile is interpolated using `numpy.interp`. When reference stations fall outside the computed profile domain, `numpy.interp` silently uses the nearest endpoint. A truncated computed profile may therefore report **zero error over 21 reference samples even though it only supports 13 samples**. The published comparison-methodology description also differs from the actual one-dimensional implementation.

## Proposed behavior

- Explicitly restrict interpolation to supported coordinates; reject non-overlapping domains.
- Report the matched-sample coverage fraction and count (not a statistical confidence bound).
- **Default full-domain validation fails** when profile coverage is incomplete, regardless of the overlap-only norm.
- `--allow-partial` explicitly enables overlap-only tolerance checks with visible coverage warnings.
- Update documentation and CLI behavior; add regression tests.

## Reproduce the patch

Download [the complete git-format patch](0001-cfd-vv-suite-profile-coverage.patch) and run against the pinned upstream commit:

```sh
git clone https://github.com/vvp-cfd/cfd-vv-suite.git
cd cfd-vv-suite
git checkout d428d076fad18b486947deb341bcf51773ecc24f
git apply ../0001-cfd-vv-suite-profile-coverage.patch
python -m pytest tools/tests -q
```

This presumes you placed the patch in the parent directory. If not, replace the path after `git apply` with its actual location.

## Validation provenance

In the original A10 local Windows study, a clean-clone patch test reported **329 passed, 5 skipped, 2 pre-existing runtime warnings**. Five added regression tests were reported failing before the patch and passing afterward. These are historical local run results, **not a GitHub Actions result or a new test run of this published copy**.

The concrete failure mode and minimal counterexample are also summarized in the independent [SWBLI validation audit](https://github.com/hengyuhang61-creator/aero-propulsion-system-id/tree/main/research/swbli-validation-audit).

## Legal and attribution scope

Original project and source context: [vvp-cfd/cfd-vv-suite](https://github.com/vvp-cfd/cfd-vv-suite) (MIT). This patch is made public separately for reproducibility and review. The upstream contribution agreement in [CONTRIBUTING.md](https://github.com/vvp-cfd/cfd-vv-suite/blob/main/CONTRIBUTING.md) has not been accepted by the account holder here; no upstream PR is claimed. Attribution to upstream original authors remains required.
