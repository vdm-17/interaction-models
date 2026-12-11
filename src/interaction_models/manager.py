"""Manager."""

from collections.abc import AsyncIterable, Callable, Iterable, Sequence
from typing import Any, Protocol

from .progress import AsyncProgressBarBase, ProgressBarBase
from .settings import MessageType


class InteractionManagerBase(Protocol):
    """Interaction manager base."""

    @classmethod
    def print(
        cls,
        message: str | None = None,
        message_type: MessageType = MessageType.DEFAULT,
        *,
        prefix: str | None = None,
        suffix: str | None = None,
        **kwargs: Any,
    ) -> None: ...

    @classmethod
    def input[Value](
        cls,
        message: str | None = None,
        *,
        default: str | None = None,
        is_password: bool = False,
        validator: Callable[[str], Value] = lambda v: v,
        message_prefix: str | None = None,
        message_suffix: str | None = None,
        prefix: str | None,
        suffix: str | None,
        **kwargs: Any,
    ) -> Value: ...

    @classmethod
    def select[Value](
        cls,
        options: Sequence[tuple[Value, str]],
        *,
        default: Value | None = None,
        title: str | None = None,
        message: str | None = None,
        message_prefix: str | None = None,
        message_suffix: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
        **kwargs: Any,
    ) -> Value: ...

    @classmethod
    def confirm(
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
    def create_progress_bar(
        cls,
        items: Iterable[Any] | None = None,
        *,
        total: int | None = None,
        description: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
        **kwargs: Any,
    ) -> ProgressBarBase: ...


class AsyncInteractionManagerBase(Protocol):
    """Asynchronous interaction mangaer base."""

    @classmethod
    async def print(
        cls,
        message: str | None = None,
        message_type: MessageType = MessageType.DEFAULT,
        *,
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
        validator: Callable[[str], Value] = lambda v: v,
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
