import pytest
from ..adb_client import AdbClient


@pytest.fixture
def adb_client() -> AdbClient:
    """Create a new AdbClient instance."""
    adb_client = AdbClient()
    result = adb_client.connect()
    assert result == True

    return adb_client
