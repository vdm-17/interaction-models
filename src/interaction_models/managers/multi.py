"""Multi manager."""

from collections.abc import (
    AsyncIterable,
    Awaitable,
    Callable,
    Iterable,
    Sequence,
)
from typing import Any, Protocol

from interaction_models.progress.asynchronous import AsyncProgressBarBase
from interaction_models.progress.synchronous import SyncProgressBarBase
from interaction_models.settings import MessageType


class MultiInteractionManagerBase(Protocol):
    """Multi interaction manager base."""

    @classmethod
    def print_sync(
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
    async def print_async(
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
    def input_sync[Value](
        cls,
        message: str | None = None,
        *,
        default: Value | None = None,
        is_password: bool = False,
        validator: Callable[[str], Value] = lambda v: v,
        message_prefix: str | None = None,
        message_suffix: str | None = None,
        prefix: str | None,
        suffix: str | None,
        **kwargs: Any,
    ) -> Value: ...

    @classmethod
    async def input_async[Value](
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
    def select_sync[Value](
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
    async def select_async[Value](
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
    def confirm_sync(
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
    async def confirm_async(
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
    def create_sync_progress_bar(
        cls,
        items: Iterable[Any] | None = None,
        *,
        total: int | None = None,
        description: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
        **kwargs: Any,
    ) -> SyncProgressBarBase: ...

    @classmethod
    async def create_async_progress_bar(
        cls,
        items: AsyncIterable[Any] | None = None,
        *,
        total: int | None = None,
        description: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
        **kwargs: Any,
    ) -> AsyncProgressBarBase: ...
