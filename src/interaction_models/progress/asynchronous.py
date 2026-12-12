"""Asynchronous progress."""

from collections.abc import AsyncIterable
from typing import Any, Protocol, Self


class AsyncProgressBarBase(Protocol):
    """Asynchronous progress bar base."""

    def __aiter__(self) -> Self: ...
    async def __anext__(self) -> Any: ...

    async def update(self, step: int = 1) -> None: ...
    async def close(self) -> None: ...


class CreateAsyncProgressBar(Protocol):
    """Create asynchronous progress bar."""

    async def __call__(
        self, 
        items: AsyncIterable[Any] | None = None,
        *,
        total: int | None = None,
        description: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
    ) -> AsyncProgressBarBase: ...
