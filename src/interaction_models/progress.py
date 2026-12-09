"""Progress."""

from collections.abc import AsyncIterable, Iterable
from typing import Any, Protocol, Self


class ProgressBarBase(Protocol):
    """Progress bar base."""
    
    @classmethod
    def create(cls, 
        items: Iterable[Any] | None = None,
        *,
        total: int | None = None,
        description: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
    ) -> Self: ...

    def __iter__(self) -> Self: ...
    def __next__(self) -> Any: ...
    
    def update(self, step: int = 1) -> None: ...
    def close(self) -> None: ...


class AsyncProgressBarBase(Protocol):
    """Asynchronous progress bar base."""

    @classmethod
    async def create(cls, 
        items: AsyncIterable[Any] | None = None,
        *,
        total: int | None = None,
        description: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
    ) -> Self: ...

    async def __aiter__(self) -> Self: ...
    async def __anext__(self) -> Any: ...

    async def update(self, step: int = 1) -> None: ...
    async def close(self) -> None: ...
