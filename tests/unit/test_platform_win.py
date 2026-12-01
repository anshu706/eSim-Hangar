"""Unit tests for Windows platform abstraction layer."""

import subprocess
from unittest.mock import MagicMock, patch

import pytest

from esim_tool_manager.errors import PlatformError
from esim_tool_manager.platform_win import (
    broadcast_environment_change,
    check_git_installed,
    check_winget_installed,
    get_user_path,
    is_admin,
    is_windows,
    run_command_safe,
    set_user_path,
)


def test_is_windows_and_is_admin() -> None:
    assert isinstance(is_windows(), bool)
    with patch("esim_tool_manager.platform_win.is_windows", return_value=False):
        assert is_admin() is False


def test_run_command_safe_timeout_and_oserror() -> None:
    with (
        patch("subprocess.run", side_effect=subprocess.TimeoutExpired(cmd=["test"], timeout=5)),
        pytest.raises(PlatformError, match="timed out"),
    ):
        run_command_safe(["test"], timeout=5)

    with (
        patch("subprocess.run", side_effect=OSError("Not found")),
        pytest.raises(PlatformError, match="Failed to run command"),
    ):
        run_command_safe(["missing_bin"])


def test_check_winget_and_git_failures() -> None:
    fail_proc = subprocess.CompletedProcess(
        args=["winget", "--version"], returncode=1, stdout="", stderr="broken"
    )
    with (
        patch("esim_tool_manager.platform_win.get_winget_path", return_value="winget.exe"),
        patch("subprocess.run", return_value=fail_proc),
        pytest.raises(PlatformError, match="winget execution failed"),
    ):
        check_winget_installed()

    with (
        patch("shutil.which", return_value=None),
        pytest.raises(PlatformError, match="Git is not found"),
    ):
        check_git_installed()


def test_get_and_set_user_path_registry_mocked() -> None:
    fake_key = MagicMock()
    fake_key.__enter__.return_value = fake_key

    with (
        patch("esim_tool_manager.platform_win.is_windows", return_value=True),
        patch("winreg.OpenKey", return_value=fake_key),
        patch("winreg.QueryValueEx", return_value=(r"C:\Bin;C:\Tools;", 2)),
    ):
        paths = get_user_path()
        assert paths == [r"C:\Bin", r"C:\Tools"]

    with (
        patch("esim_tool_manager.platform_win.is_windows", return_value=True),
        patch("winreg.OpenKey", return_value=fake_key),
        patch("winreg.SetValueEx") as mock_set,
        patch("esim_tool_manager.platform_win.broadcast_environment_change") as mock_bcast,
    ):
        set_user_path([r"C:\Bin", r"C:\Bin", r"C:\Tools", " "])
        mock_set.assert_called_once()
        mock_bcast.assert_called_once()


def test_broadcast_environment_change_non_windows() -> None:
    with patch("esim_tool_manager.platform_win.is_windows", return_value=False):
        broadcast_environment_change()
