# Releasing `pyglass-portable`

Portable wheels + sdist are built and published to PyPI by
[`.github/workflows/pyglass-portable-release.yml`](.github/workflows/pyglass-portable-release.yml)
on a `portable-v*` tag, via PyPI **Trusted Publishing** (no stored token). This is
separate from upstream's `release.yml` (which publishes `glassppy` on `v*.*.*`).

## One-time setup

1. On PyPI, add a **Trusted Publisher** (a "pending publisher" before the first
   upload) for project `pyglass-portable`:
   - Owner / repository: `iandriver` / `pyglass`
   - Workflow filename: `pyglass-portable-release.yml`
   - Environment name: `pypi`
2. Create the GitHub Environment named `pypi` in this repo (no secrets needed —
   OIDC).

## Cut a release

1. Set the version in `pyproject.toml` (`[project].version`). Track the upstream
   source version; add a `.postN` suffix for repackage-only rebuilds of the same
   upstream version (e.g. `2.1.0.post1`).
2. Tag and push (note the `portable-` prefix):
   ```bash
   git tag portable-v2.1.0
   git push origin portable-v2.1.0
   ```
   Builds Linux x86_64 (AVX2) + macOS arm64 (NEON) wheels and the sdist, then
   publishes them.

Installs with `uv pip install pyglass-portable` once published; imports as `glass`.

## Dry run / local build

- Actions → *pyglass-portable release* → *Run workflow* builds all wheels without
  publishing (the publish step is gated on the tag).
- Local: `cd python && python setup.py bdist_wheel` (or `python -m build` from the
  repo root, which uses this root `pyproject.toml` / `setup.py`).

## Notes

- Wheels are per-CPython version (cp39–cp313) since the pybind11 module isn't abi3.
- Only Linux x86_64 and macOS arm64 wheels are built. **Intel macOS** (GitHub's
  macos-13 runners are effectively unallocatable) and **Linux aarch64** are served
  by the sdist for now; add a QEMU/native-arm job (aarch64) or revisit the Intel
  runner if coverage is needed.
- If the upstream portability PR (zilliztech/pyglass#24) merges and upstream ships
  portable `glassppy` wheels, this package can be retired.
