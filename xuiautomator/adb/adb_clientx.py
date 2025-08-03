import subprocess
from subprocess import CompletedProcess


class AdbClientX(object):

    def get_device_list(self, extended=False) -> None:
        if extended:
            cmd = "devices -l"
        else:
            cmd = "devices"

        result = self._adb_command(cmd)
        print(result)

    def get_shell_top(self) -> None:
        result = self._adb_shell("top")
        print(result)

    def _adb_shell(self, command: str) -> CompletedProcess[str]:
        return self._adb_command("shell " + command)

    def _adb_command(self, command: str) -> CompletedProcess[str]:
        return subprocess.run("adb " + command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
