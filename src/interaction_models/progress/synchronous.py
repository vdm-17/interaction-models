"""Synchronous progress."""

from collections.abc import Iterable
from typing import Any, Protocol, Self


class SyncProgressBarBase(Protocol):
    """Synchronous progress bar base."""

    def __iter__(self) -> Self: ...
    def __next__(self) -> Any: ...
    
    def update(self, step: int = 1) -> None: ...
    def close(self) -> None: ...


class CreateSyncProgressBar(Protocol):
    """Create synchronous progress bar."""

    def __call__(
        self, 
        items: Iterable[Any] | None = None,
        *,
        total: int | None = None,
        description: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
    ) -> SyncProgressBarBase: ...
