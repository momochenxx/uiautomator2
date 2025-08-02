import os
import socket
import subprocess
import time

from . import adb_utils
from ._adb_error import *


class AdbConnection(object):

    def __init__(self, adb_host: str, adb_port: int) -> None:
        self.__adb_host = adb_host.strip() if adb_host else None
        self.__adb_port = adb_port
        self.__adb_socket: socket = None

    def connect(self) -> bool:
        result_socket = None
        try:
            # 第一次尝试连接
            result_socket = self._connect_socket()
        except AdbError:
            pass
        # 如果没有连接成功，尝试启动start adb server再次尝试连接
        if result_socket is None:
            # 检查一下adb命令是否存在
            adb_path = adb_utils.get_adb_path()
            if adb_path is None:
                raise AdbError('adb path is not set')

            # 使用命令start adb server
            flags = subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
            subprocess.run([adb_path, "start-server"], timeout=20.0, creationflags=flags)
            result_socket = self._connect_socket()

        self.__adb_socket = result_socket
        return True

    def disconnect(self):
        if self.__adb_socket is None:
            return

        try:
            self.__adb_socket.shutdown(socket.SHUT_WR)
            time.sleep(0.1)
        except OSError:
            pass
        self.__adb_socket.close()
        self.__adb_socket = None

    def send_messages(self, msg: str) -> None:
        msg_bytes = msg.encode('utf-8')
        self.__adb_socket.send("{:04x}".format(len(msg_bytes)).encode("utf-8") + msg_bytes)

    def receive_message(self, size: int) -> bytes:
        try:
            return self.__adb_socket.recv(size)
        except socket.timeout:
            raise AdbError("socket timeout")

    def read_message(self, size: int = None) -> bytes:

        if size is None:
            size = int(self.receive_message(4), 16)

        recv_data = bytearray()
        index = 0

        while index < size:
            chunk = self.__adb_socket.recv(min((size - index), 1024))
            if not chunk:
                break

            recv_data += chunk
            index += len(chunk)

        return recv_data

    def _connect_socket(self) -> socket:
        host = self.__adb_host
        port = self.__adb_port

        if not host or port <= 0:
            raise AdbError('adb host:%s or port:%d must be set' % (self.__adb_host, self.__adb_port))

        adb_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        adb_socket.settimeout(5)

        try:
            adb_socket.connect((host, port))
            adb_socket.settimeout(None)
            return adb_socket
        except socket.timeout as ex:
            # windows raise timeout, mac raise connection error
            raise AdbConnectionTimeout("connect to adb server timeout:%s" % ex)
        except socket.error as ex:
            raise AdbConnectionError("connect to adb server failed: %s" % ex)
