"""The built wheel must ship the data files the CLI reads at runtime."""

import subprocess
import zipfile
from pathlib import Path

REPO = Path(__file__).parent.parent
DATA = REPO / "src" / "skogcli" / "data"


def test_wheel_contains_data_files(tmp_path):
    subprocess.run(
        ["uv", "build", "--wheel", "--out-dir", str(tmp_path)],
        cwd=REPO,
        check=True,
        capture_output=True,
    )
    wheel = next(tmp_path.glob("*.whl"))
    shipped = set(zipfile.ZipFile(wheel).namelist())

    files = [*DATA.glob("*.json"), *DATA.rglob("*.sh")]
    expected = {str(f.relative_to(REPO / "src")) for f in files}

    assert expected
    assert expected <= shipped
