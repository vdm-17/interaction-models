"""Asynchronous manager."""

from collections.abc import AsyncIterable, Awaitable, Callable, Sequence
from typing import Any, Protocol

from interaction_models.progress.asynchronous import AsyncProgressBarBase
from interaction_models.settings import MessageType


class AsyncInteractionManagerBase(Protocol):
    """Asynchronous interaction mangaer base."""

    @classmethod
    async def print(
        cls,
        message: str | None = None,
        message_type: MessageType = MessageType.DEFAULT,
        *,
        message_prefix: str | None = None,
        message_suffix: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
        **kwargs: Any,
    ) -> None: ...

    @classmethod
    async def input[Value](
        cls,
        message: str | None = None,
        *,
        default: Value | None = None,
        is_password: bool = False,
        validator: (
            Callable[[str], Value] | Callable[[str], Awaitable[Value]]
        ) = lambda v: v,
        message_prefix: str | None = None,
        message_suffix: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
        **kwargs: Any,
    ) -> Value: ...

    @classmethod
    async def select[Value](
        cls,
        options: Sequence[tuple[Value, str]],
        *,
        default: Value | None = None,
        message: str | None = None,
        message_prefix: str | None = None,
        message_suffix: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
        **kwargs: Any,
    ) -> Value: ...

    @classmethod
    async def confirm(
        cls,
        message: str | None = None,
        *,
        default: bool | None = None,
        message_prefix: str | None = None,
        message_suffix: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
        **kwargs: Any,
    ) -> bool: ...

    @classmethod
    async def create_progress_bar(
        cls,
        items: AsyncIterable[Any] | None = None,
        *,
        total: int | None = None,
        description: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
        **kwargs: Any,
    ) -> AsyncProgressBarBase: ...
