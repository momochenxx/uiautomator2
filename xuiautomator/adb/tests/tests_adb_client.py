from ..adb_client import AdbClient


# def test_connect(adb_client: AdbClient) -> None:
#     result = adb_client.connect()
#     assert result == True


def test_get_adb_server_version(adb_client: AdbClient) -> None:
    result = adb_client.get_adb_server_version()
    print("\nadb server version: {}".format(result))
    assert isinstance(result, int)

