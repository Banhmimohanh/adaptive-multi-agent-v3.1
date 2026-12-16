# Local package benchmark

Run from the repository root with Python 3.12+:

```bash
python scripts/benchmark_package.py --runs 15
```

The script measures end-to-end CLI wall time, including Python process startup. It runs two warmups before each operation's 15 measured trials. Installation uses a new temporary project each time and excludes cleanup. The 95th percentile is the nearest-rank sample.

## Measured baseline

Windows on AMD64, Python 3.12.16, original V3.1 ZIP (22,987 bytes and 19 files).

| Operation | Median | P95 |
| --- | ---: | ---: |
| Validate source and ZIP | 172.9 ms | 216.9 ms |
| Install into a fresh project | 633.7 ms | 798.3 ms |

These are local package-handling results from one machine. They measure neither model-call latency nor the quality or cost of agent responses.
