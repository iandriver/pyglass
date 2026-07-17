"""Root build shim for the `pyglass-portable` repackage.

Upstream's setup.py lives in `python/` and references `../glass` / `../third_party`
relative to that directory. Building from the repo root instead makes the project
self-contained (`glass/` and `third_party/` sit right here), which is what
cibuildwheel needs. `python/build_extension.py` already resolves its sources and
include dirs relative to the current working directory, so this shim just calls
into it from the root.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "python"))

from build_extension import create_extension, get_build_ext_cmdclass  # noqa: E402
from setuptools import setup  # noqa: E402

setup(
    ext_modules=create_extension(os.environ.get("GLASS_VERSION", "2.1.0")),
    cmdclass=get_build_ext_cmdclass(),
    package_dir={"": "python"},
    packages=["ann_dataset"],
)
