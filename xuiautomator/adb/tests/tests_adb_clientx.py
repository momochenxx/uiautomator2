from xuiautomator.adb import AdbClientX


def test_get_device_list()->None:
    clientX = AdbClientX()
    result = clientX.get_device_list()

def test_get_shell_top()->None:
    clientX = AdbClientX()
    result = clientX.get_shell_top()