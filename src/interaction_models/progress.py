"""Progress."""

from collections.abc import Iterable
from typing import Any, Protocol, Self


class ProgressBarBase(Protocol):
    """Progress bar base."""
    
    @classmethod
    def create(cls, 
        items: Iterable[Any] | None = None,
        *,
        total: int | None = None,
        description: str | None = None,
    ) -> Self: ...
    def update(self, step: int = 1) -> None: ...
    def close(self) -> None: ...


class AsyncProgressBarBase(Protocol):
    """Asynchronous progress bar base."""

    @classmethod
    async def create(cls, 
        items: Iterable[Any] | None = None,
        *,
        total: int | None = None,
        description: str | None = None,
    ) -> Self: ...
    async def update(self, step: int = 1) -> None: ...
    async def close(self) -> None: ...
