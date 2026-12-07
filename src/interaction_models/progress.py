"""Progress."""

from typing import Protocol


class ProgressBarBase(Protocol):
    """Progress bar base."""

    def update(self, step: int = 1) -> None: ...
    def close(self) -> None: ...


class AsyncProgressBarBase(Protocol):
    """Asynchronous progress bar base."""

    async def update(self, step: int = 1) -> None: ...
    async def close(self) -> None: ...
