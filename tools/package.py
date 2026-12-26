#!/usr/bin/env python3
"""Build the standalone skill ZIP from the same file list as install.py."""
from pathlib import Path
import sys
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from install import FILES, NAME, SOURCE, files


def build(output):
    data = files(SOURCE)
    for name in ("LICENSE", "NOTICE"):
        if data[name] != (ROOT / name).read_bytes():
            raise ValueError(f"Root and packaged {name} differ")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as scratch:
        path = Path(scratch) / output.name
        with ZipFile(path, "w") as archive:
            for name in sorted(FILES):
                info = ZipInfo(f"{NAME}/{name}")  # Fixed date and mode across builds.
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, data[name], compress_type=ZIP_DEFLATED, compresslevel=9)
        with ZipFile(path) as archive:
            if archive.testzip() or len(archive.namelist()) != len(data):
                raise ValueError("Invalid ZIP or duplicate path")
            for name, content in data.items():
                if archive.read(f"{NAME}/{name}") != content:
                    raise ValueError(f"Archive mismatch for {name}")
        path.replace(output)
    print(f"Verified {len(data)} files in {output}")


if __name__ == "__main__":
    build(ROOT / "dist" / f"{NAME}.zip")
