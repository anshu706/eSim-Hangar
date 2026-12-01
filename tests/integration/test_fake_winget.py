"""Integration tests exercising real subprocess calls against a fake local winget."""

import os
from pathlib import Path
from unittest.mock import patch

import pytest

from esim_tool_manager.cli import main
from esim_tool_manager.detector import ToolStatus
from esim_tool_manager.registry import ToolRegistry


def _create_fake_winget(bin_dir: Path) -> Path:
    """Create a real Windows batch shim named winget.cmd in bin_dir."""
    bin_dir.mkdir(parents=True, exist_ok=True)
    shim = bin_dir / "winget.cmd"
    shim.write_text(
        "@echo off\r\n"
        'if "%1"=="--version" (\r\n'
        "  echo v1.99.0-fake\r\n"
        "  exit /b 0\r\n"
        ")\r\n"
        'if "%1"=="show" (\r\n'
        "  echo Found Git [Git.Git]\r\n"
        "  echo Version: 2.58.0\r\n"
        "  exit /b 0\r\n"
        ")\r\n"
        'if "%1"=="install" (\r\n'
        "  echo Successfully installed %*\r\n"
        "  exit /b 0\r\n"
        ")\r\n"
        "exit /b 1\r\n",
        encoding="utf-8",
    )
    return shim


def test_fake_winget_init_and_update_check(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Integration 1: Execute init and update check against a real fake winget.cmd on PATH."""
    fake_bin = tmp_path / "fake_bin"
    _create_fake_winget(fake_bin)
    monkeypatch.setenv("PATH", f"{fake_bin}{os.pathsep}{os.environ.get('PATH', '')}")

    assert main(["init"]) == 0
    out_init = capsys.readouterr().out
    assert "v1.99.0-fake" in out_init
    assert "vv1.99.0-fake" not in out_init

    assert main(["update", "check"]) == 0
    out_upd = capsys.readouterr().out
    assert "2.58.0" in out_upd


def test_fake_winget_install_flow(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    mock_registry: ToolRegistry,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Integration 2: Execute winget install via subprocess against fake winget.cmd."""
    fake_bin = tmp_path / "fake_bin"
    _create_fake_winget(fake_bin)
    monkeypatch.setenv("PATH", f"{fake_bin}{os.pathsep}{os.environ.get('PATH', '')}")

    missing_git = ToolStatus("git", "Git", "MISSING", None, "2.30.0", "2.56.1", None)
    installed_git = ToolStatus(
        "git", "Git", "OK", "2.56.1", "2.30.0", "2.56.1", str(fake_bin / "git.exe")
    )

    with (
        patch("esim_tool_manager.cli.ToolRegistry", return_value=mock_registry),
        patch(
            "esim_tool_manager.detector.ToolDetector.detect_tool",
            side_effect=[missing_git, installed_git],
        ),
    ):
        assert main(["install", "git", "--yes"]) == 0
        out = capsys.readouterr().out
        assert "Successfully installed Git" in out


def test_fake_winget_update_and_rollback_flow(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    mock_registry: ToolRegistry,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Integration 3: Execute winget update and rollback via subprocess against fake winget.cmd."""
    fake_bin = tmp_path / "fake_bin"
    _create_fake_winget(fake_bin)
    monkeypatch.setenv("PATH", f"{fake_bin}{os.pathsep}{os.environ.get('PATH', '')}")

    assert main(["init"]) == 0

    outdated_git = ToolStatus(
        "git", "Git", "OUTDATED", "2.40.0", "2.30.0", "2.56.1", str(fake_bin / "git.exe")
    )
    updated_git = ToolStatus(
        "git", "Git", "OK", "2.56.1", "2.30.0", "2.56.1", str(fake_bin / "git.exe")
    )

    with (
        patch("esim_tool_manager.cli.ToolRegistry", return_value=mock_registry),
        patch(
            "esim_tool_manager.detector.ToolDetector.detect_tool",
            side_effect=[outdated_git, outdated_git, outdated_git, updated_git],
        ),
    ):
        # First update populates state record; second seed ensures previous_version is recorded
        assert main(["install", "git", "--yes", "--dry-run"]) == 0
        assert main(["update", "git", "--yes"]) == 0
        out_upd = capsys.readouterr().out
        assert "Updated Git" in out_upd

    # Seed a prior version and run rollback against fake winget.cmd
    from esim_tool_manager.state import StateManager

    state_mgr = StateManager()
    state_mgr.save_record("git", "2.40.0", "winget", str(fake_bin / "git.exe"))
    state_mgr.save_record("git", "2.56.1", "winget", str(fake_bin / "git.exe"))

    assert main(["rollback", "git", "--yes"]) == 0
    out_rb = capsys.readouterr().out
    assert "rolled back Git to version 2.40.0" in out_rb
