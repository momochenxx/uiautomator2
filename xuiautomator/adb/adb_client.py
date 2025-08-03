from ._adb_error import *
from ..adb import AdbConnection
from ..adb import adb_constants
from ..adb import AdbDeviceInfo

_OKAY = b"OKAY"
_FAIL = b"FAIL"


class AdbClient(object):
    def __init__(self, adb_host: str = None, adb_port: int = None) -> None:
        self.__adb_host = adb_host if adb_host else adb_constants.ADB_SERVICE_HOST
        self.__adb_part = adb_port if adb_port else adb_constants.ADB_SERVICE_PORT
        self.__adb_connection: AdbConnection = AdbConnection(self.__adb_host, self.__adb_part)

    def connect(self) -> bool:
        return self.__adb_connection.connect()

    def disconnect(self) -> None:
        pass

    def get_adb_server_version(self) -> int:
        self._send_message_and_check("host:version")
        return int(self.__adb_connection.read_message(), 16)

    def get_device_list(self, extended=False) -> list:
        if extended:
            cmd = "host:devices-l"
        else:
            cmd = "host:devices"

        self._send_message_and_check(cmd)
        device_list_infos = []

        result_data = self.__adb_connection.read_message()
        if not result_data:
            raise AdbError("result data is None")
        result_str = result_data.decode("utf-8", errors="replace")
        print("\n result_str: {}".format(result_str))

        for line in result_str.splitlines():
            parts = line.split()
            num_required_fields = 2
            tags = {}
            if len(parts) < num_required_fields:
                continue
            if extended:
                for part in parts[num_required_fields:]:
                    fields = part.split(':', 1)
                    if len(fields) != 2:
                        continue
                    tags[fields[0]] = fields[1]

            device_list_infos.append(AdbDeviceInfo(serial=parts[0], state=parts[1], tags=tags))
        return device_list_infos

    def send_shell(self, cmd: str) -> str:
        pass

    def send_messages(self, msg: str) -> int:
        pass

    def receive_messages(self) -> bytes:
        pass

    def start_adb_server(self) -> None:
        pass

    def stop_adb_server(self) -> None:
        pass

    def check_send_message_okay(self) -> None:
        data = self.__adb_connection.receive_message(4)

        if data == _OKAY:
            return

        if data == _FAIL:
            raise AdbError(self.__adb_connection.read_message())

        raise AdbError("Unknown data: %r" % data)

    def _send_message_and_check(self, msg: str, is_check_okay: bool = True):
        self.__adb_connection.send_messages(msg)
        if is_check_okay:
            self.check_send_message_okay()
