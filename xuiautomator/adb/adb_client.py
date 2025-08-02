from ._adb_error import *
from ..adb import AdbConnection
from ..adb import adb_constants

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
        self.__adb_connection.send_messages("host:version")
        self.check_send_message_okay()
        return int(self.__adb_connection.read_message(), 16)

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
