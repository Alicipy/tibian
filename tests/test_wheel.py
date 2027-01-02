import os
import subprocess
import sys
from pathlib import Path


def run(command: list[str], *, cwd: Path) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stdout + result.stderr
    return result


def test_built_wheel_installs_and_reads_config_outside_checkout(tmp_path: Path) -> None:
    project = Path(__file__).resolve().parents[1]
    dist = tmp_path / "dist"
    dist.mkdir()

    run(["uv", "build", "--wheel", "--out-dir", str(dist)], cwd=project)
    wheel = next(dist.glob("*.whl"))

    environment = tmp_path / "environment"
    run(["uv", "venv", "--python", sys.executable, str(environment)], cwd=tmp_path)
    python = environment / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    run(["uv", "pip", "install", "--python", str(python), str(wheel)], cwd=tmp_path)

    working_directory = tmp_path / "installed-run"
    working_directory.mkdir()
    (working_directory / "config.yaml").write_text("sources: []\ndestinations: []\n", encoding="utf-8")
    command = environment / ("Scripts/tibian.exe" if os.name == "nt" else "bin/tibian")
    run([str(command)], cwd=working_directory)
