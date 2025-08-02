from .. import adb_utils


def test_get_adb_path() -> None:
    result = adb_utils.get_adb_path()
    assert result


def test_check_adb_command_exists() -> None:
    result = adb_utils.check_adb_command_exists()
    assert result
