# Native FFI characterization

Use this harness to measure the portable operations shared by the language SDKs: bundle identity, canonical diagnostic admission, contract validation, portable compilation, and one retained impact-page query. Before timing, it checks that the vendored cross-leaf fixtures give their exact expected identities, diagnostic bytes, compilation digests and page result.

Run the five-observation smoke check against the local extension module:

```sh
PYTHONPATH=python python3 benches/native_ffi.py \
  tests/fixtures/cross-leaf.v1 --smoke
```

A 201-observation characterization needs you to name the source commit, the run and the hardware:

```sh
PALE_FFI_BENCH_SOURCE_COORDINATE='main@full-commit-id' \
PALE_FFI_BENCH_RUN_COORDINATE='local-run-id' \
PALE_FFI_BENCH_HARDWARE='machine and CPU identity' \
PYTHONPATH=python python3 benches/native_ffi.py tests/fixtures/cross-leaf.v1
```

The harness emits a checksum-sealed TSV report to standard output and stores no result in the repository. Latencies are absolute calls through the Python binding, not a subtraction from a Rust baseline. Byte columns count only caller-visible payload values that must cross or be observed at the boundary. They are conservative lower bounds on copied bytes; they do not measure allocator traffic, ABI framing, resident memory or hardware movement. Results show local leaf latency and fixture equivalence only, so they say nothing about equal leaf eligibility, production workload performance, release readiness, resident admission or native effects.
