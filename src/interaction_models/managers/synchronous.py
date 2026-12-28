"""Synchronous manager."""

from collections.abc import Callable, Iterable, Sequence
from typing import Any, Protocol

from interaction_models.progress.synchronous import SyncProgressBarBase
from interaction_models.settings import MessageType


class SyncInteractionManagerBase(Protocol):
    """Synchronous interaction manager base."""

    @classmethod
    def print(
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
    ) -> SyncProgressBarBase: ...
