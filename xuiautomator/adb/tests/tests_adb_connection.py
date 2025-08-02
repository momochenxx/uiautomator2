from .._adb_connection import AdbConnection
from xuiautomator.adb import adb_constants


def test_adb_connect() -> None:
    adb_connection = AdbConnection(adb_constants.ADB_SERVICE_HOST, adb_constants.ADB_SERVICE_PORT)
    result = adb_connection.connect()
    assert result == True
