from dataclasses import dataclass, field


@dataclass
class AdbDeviceInfo:
    serial: str
    state: str
    tags: dict[str, str] = field(default_factory=dict)
