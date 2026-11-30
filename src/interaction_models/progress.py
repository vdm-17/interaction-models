"""Interaction with user."""

from typing import Protocol


class ProgressBarBase(Protocol):
    """Progress bar base."""

    def update(self, step: int = 1) -> None: ...
    def close(self) -> None: ...
