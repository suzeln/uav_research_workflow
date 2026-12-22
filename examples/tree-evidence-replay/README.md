# Cutoff-aware Tree Inventory Replay

A standalone synthetic example of evidence delivery in civilian tree inventory. The question is whether a map reflects what was valid **at the reporting deadline**, despite delayed and out-of-order deliveries. This is a small software correctness experiment, not flight or perception performance.

## Reproduce

Linux/macOS/WSL, Python 3.9+ (standard library only); tested on Python 3.12.16.

```sh
sh reproduce.sh
```

The command runs seven tests and regenerates both CSVs. No external services, hardware or hidden data.

## Same-start comparison

Both policies receive identical event streams (including explicit withdrawals and publication times) with cutoff T = 10 s. The reasonable baseline retains the latest delivered event by physical-tree ID, including withdrawals; it already handles publication cutoff and is not a naive numeric-only counter. The revised policy additionally discards lower revisions and handles exact duplicate deliveries idempotently. A revision must increase when valid tree state changes. Conflicting same-revision payloads visible by the cutoff raise an error, including conflicts for superseded revisions. Post-cutoff deliveries do not affect earlier states. Publication time is not acquisition time, and timestamps tied at delivery use input order.

`events.csv` lists all input records; `all_samples.csv` lists every scenario and both snapshots, including withheld and inaccurate estimates. Expected snapshots are specified independently in the scenario fixture. A separate synthetic physical reference scores released diameters within an inclusive ±10 mm; neither policy reads this reference.

| Metric | Last delivery | Revision-aware |
|---|---:|---:|
| Exact snapshot agreement (12 scenarios) | 7 | 12 |
| Correct released measurements summed over scenarios | 6 | 7 |

The latter count is *not* a substitute for correctness: stale release can mistakenly raise it. The expected count across scenarios is 7. See `late_stale_release` for the failure timeline.

## Known limitations

The fixture is deliberately constructed to test software semantics and is not a random sample of real conditions. Revision order and stable physical identities are trusted input, with no estimator, dynamics, LiDAR noise, geometry, association, safety, or field reference data. This method cannot repair a newer but wrong diameter; see `newer_wrong_diameter`. It establishes no empirical accuracy improvement, autonomy, paper contribution or flight readiness.

## Review challenge

Start with only the README and run the command. Pick any row of the results table and explain which events were visible at cutoff, which revision is authoritative, and whether the released diameter is accurate. Add a failing test before changing the implementation.

All code and scenarios are original synthetic examples. No research-lab project sources or field data are included.
