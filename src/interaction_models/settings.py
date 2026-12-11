"""Settings."""

from enum import StrEnum


class MessageType(StrEnum):
    """Message type."""

    DEFAULT = "default"
    IMPORTANT = "important"
    TITLE = "title"
    SUBTITLE = "subtitle"
    SUCCESS = "success"
    WARNING = "warning"
    EXCEPTION = "exception"
    ERROR = "error"
