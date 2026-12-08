"""Manager."""

from collections.abc import Callable, Iterable
from typing import Any, Protocol

from .progress import AsyncProgressBarBase, ProgressBarBase
from .settings import MessageType


class InteractionManagerBase(Protocol):
    """Interaction manager base."""

    @classmethod
    def print(
        cls,
        message: object = None,
        message_type: MessageType = MessageType.DEFAULT,
        *,
        end: str | None = None,
    ) -> None: ...

    @classmethod
    def input(
        cls,
        message: str | None = None,
        *,
        choices: list[str] | None = None,
        default: str | None = None,
        is_password: bool = False,
        validator: Callable[[str], str],
    ) -> str: ...

    @classmethod
    def select[Value](
        cls,
        *options: Value | tuple[Value, str],
        default: Value | None = None,
        title: str | None = None,
        message: str | None = None,
    ) -> Value: ...

    @classmethod
    def confirm(
        cls,
        message: str | None = None,
        default: bool | None = None,
    ) -> bool: ...

    @classmethod
    def create_progress_bar(
        cls,
        items: Iterable[Any] | None = None,
        *,
        total: int | None = None,
        description: str | None = None,
    ) -> ProgressBarBase: ...


class AsyncInteractionManagerBase(Protocol):
    """Asynchronous interaction mangaer base."""

    @classmethod
    async def print(
        cls,
        message: object = None,
        message_type: MessageType = MessageType.DEFAULT,
        *,
        end: str | None = None,
    ) -> None: ...

    @classmethod
    async def input(
        cls,
        message: str | None = None,
        *,
        choices: list[str] | None = None,
        default: str | None = None,
        is_password: bool = False,
        validator: Callable[[str], str],
    ) -> str: ...

    @classmethod
    async def select[Value](
        cls,
        *options: Value | tuple[Value, str],
        default: Value | None = None,
        title: str | None = None,
        message: str | None = None,
    ) -> Value: ...

    @classmethod
    async def confirm(
        cls,
        message: str | None = None,
        default: bool | None = None,
    ) -> bool: ...

    @classmethod
    async def create_progress_bar(
        cls,
        items: Iterable[Any] | None = None,
        *,
        total: int | None = None,
        description: str | None = None,
    ) -> AsyncProgressBarBase: ...
