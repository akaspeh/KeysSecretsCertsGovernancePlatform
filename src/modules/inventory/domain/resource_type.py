from enum import Enum


class ResourceType(str, Enum):
    """
    Defines types of security-related resources.
    """

    SECRET = "secret"
    CERTIFICATE = "certificate"
    KEY = "key"
    CONFIG = "config"
    SERVICE = "service"
