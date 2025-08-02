import subprocess
from shutil import which

from . import _adb_constants as adb_constants
from ._adb_error import AdbError


def check_adb_command_exists() -> bool:
    adb_path = get_adb_path()
    if not adb_path:
        raise AdbError("adb path is empty")

    cmd = [adb_path, "version"]
    return check_command_call(cmd)


def get_adb_path() -> str:
    adb_path = which(adb_constants.ADB_COMMAND_NAME)
    return adb_path


def check_command_call(cmd: list[str]) -> bool:
    try:
        subprocess.check_call(cmd)
        return True
    except (OSError, ValueError, subprocess.CalledProcessError):
        return False
