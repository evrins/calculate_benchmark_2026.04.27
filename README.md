# calcul_bench

Small cross-language benchmark for the same CPU-bound numeric loop.

Each implementation runs `100_000_000` iterations and accumulates:

```text
sin(i) + cos(i) + sqrt(i) + log(i + 1)
```

The programs print:

- final accumulated result
- duration in seconds
- nanoseconds per iteration

## Implementations

| Language | Directory | Notes |
| --- | --- | --- |
| C++ | `cpp_impl/` | CMake project with debug and release builds |
| Rust | `rust_impl/` | Cargo project with debug and release builds |
| Go | `go_impl/` | Go module, release-style build task |
| Python | `py_impl/` | Standard Python implementation |
| NumPy | `numpy_impl/` | Chunked NumPy vectorized implementation |
| JavaScript | `js_impl/` | Node.js implementation |
| Java | `java_impl/` | `javac` compiled implementation |
| C# | `csharp_impl/` | .NET console project |

## Requirements

The repo uses [`mise`](https://mise.jdx.dev/) as the task runner.

Depending on the implementation you run, you also need the relevant toolchain:

- CMake and a C++ compiler
- Rust and Cargo
- Go
- Python and `uv`
- Node.js
- JDK
- .NET SDK

If `mise` reports that the config is untrusted, run:

```bash
mise trust
```

## Tasks

List available tasks:

```bash
mise tasks
```

Run all benchmarks in sequence:

```bash
mise run bench:run-sequence
```

Run individual implementations:

```bash
mise run cpp:run-debug
mise run cpp:run-release

mise run rust:run-debug
mise run rust:run-release

mise run go:run
mise run py:run
mise run numpy:run
mise run js:run
mise run java:run
mise run csharp:run
```

Build-only tasks:

```bash
mise run cpp:build-debug
mise run cpp:build-release
mise run rust:build-debug
mise run rust:build-release
mise run go:build
mise run java:build
mise run csharp:build
```

## Results

Sample results are stored in `data.csv`.

Test hardware for the sample results:

| Item | Value |
| --- | --- |
| Machine | MacBook Pro |
| Chip | Apple M2 Pro |
| CPU cores | 12 total, 8 performance and 4 efficiency |
| Memory | 32 GB |
| OS architecture | Darwin arm64 |

| Implementation | Time (s) |
| --- | ---: |
| cpp-debug | 1.54443 |
| cpp-release | 1.00311 |
| rust-debug | 2.501266792 |
| rust-release | 0.999885334 |
| go | 1.196380 |
| js | 14.523067875 |
| java | 8.991089459 |
| csharp | 1.3637113 |
| py | 12.336560249328613 |
| numpy | 1.6164212226867676 |

The generated bar chart is available at `data_bar_chart.svg`.

![Benchmark duration bar chart](data_bar_chart.svg)

## Notes

Benchmark timings depend heavily on hardware, compiler/runtime versions, optimization level, warm-up behavior, and system load. Treat the included results as a local snapshot, not a general language ranking.
