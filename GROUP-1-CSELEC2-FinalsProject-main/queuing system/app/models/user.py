from dataclasses import dataclass


@dataclass
class AdminUser:
    username: str
    password: str
