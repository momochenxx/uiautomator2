__all__ = ['AdbError', 'AdbConnectionError', 'AdbConnectionTimeout']


class AdbError(Exception):
    pass


class AdbConnectionError(AdbError):
    pass


class AdbConnectionTimeout(AdbError):
    pass
