"""Check the native dependency needed by locked Windows installations."""

import tomllib
from pathlib import Path

import pytest


@pytest.mark.parametrize("abi", ["cp314", "cp315"])
def test_windows_broker_wheel_available(abi: str) -> None:
    """The broker has no source distribution to fall back on."""
    lockfile = Path(__file__).resolve().parents[1] / "uv.lock"
    packages = tomllib.loads(lockfile.read_text(encoding="utf-8"))["package"]
    runtime = next(pkg for pkg in packages if pkg["name"] == "pymsalruntime")
    assert any(
        wheel["url"].endswith(f"-{abi}-{abi}-win_amd64.whl")
        for wheel in runtime["wheels"]
    ), f"pymsalruntime {runtime['version']} lacks a Windows x64 wheel for {abi}"
