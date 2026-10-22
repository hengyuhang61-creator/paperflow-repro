# Synthetic manifest example

`observations.csv` is a hand-authored, dimensionless five-sample fixture.
It is not CFD output, a physical time history, or a reproduced paper result.
Its only purpose is to exercise manifest and artifact-integrity validation.

From the repository root:

```sh
paperflow-repro validate examples/synthetic/run.json --check-artifacts
```

The status fields in `run.json` describe fixture preparation. A successful
validation command does not change them or establish scientific validity.
