"""Settings."""

from enum import StrEnum


class MessageType(StrEnum):
    """Message type."""

    DEFAULT = "default"
    HIGHLIGHT = "highlight"
    TITLE_LEVEL_1 = "title_level_1"
    TITLE_LEVEL_2 = "title_level_2"
    PROGRESS = "progress"
    SUCCESS = "success"
    WARNING = "warning"
    ERROR = "error"
