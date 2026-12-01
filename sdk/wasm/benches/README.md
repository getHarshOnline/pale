# Native FFI characterization

Use this harness to measure the portable operations shared with the native language SDKs: bundle identity, canonical diagnostic admission, contract validation, portable compilation, and one retained impact-page query. Before timing, it proves that the vendored cross-leaf fixtures give their exact identities, diagnostic bytes, compilation digests and page result. Sharing these operations with the native SDKs does not widen WASM's effect-free eligibility.

Run the five-observation smoke check against the existing Node-target build:

```sh
npm run bench:smoke
```

A 201-observation characterization needs you to name the source commit, the run and the hardware:

```sh
npm run bench:build
PALE_FFI_BENCH_SOURCE_COORDINATE='main@full-commit-id' \
PALE_FFI_BENCH_RUN_COORDINATE='local-run-id' \
PALE_FFI_BENCH_HARDWARE='machine and CPU identity' \
node benches/native_ffi.mjs \
  ./target/wasm-pack-bench-node/pale_wasm.js ./tests/fixtures/cross-leaf.v1
```

The harness emits a checksum-sealed TSV report to standard output and stores no result in the repository. Latencies are absolute host-to-WASM calls, not a subtraction from a Rust baseline. Byte columns count only caller-visible payload values that must cross or be observed at the boundary. They are conservative lower bounds on copied bytes, not allocator traffic, ABI framing, linear-memory traffic or hardware movement. Results prove only local leaf latency and fixture equivalence; they do not prove equal leaf eligibility, browser performance, release readiness, resident admission or native effects.
