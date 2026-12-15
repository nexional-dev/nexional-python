from __future__ import annotations

from typing import Dict

from typing_extensions import Literal, TypedDict, final


@final
class NotGiven:
    """Marca un argumento que no se ha pasado (distinto de ``None``, que envía ``null``)."""

    _instance: NotGiven | None = None

    def __new__(cls) -> NotGiven:
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __bool__(self) -> Literal[False]:
        return False

    def __repr__(self) -> str:
        return "NOT_GIVEN"


NOT_GIVEN = NotGiven()


class RequestOptions(TypedDict, total=False):
    """Opciones de una petición concreta."""

    timeout: float
    """Segundos antes de abortar cada intento."""
    max_retries: int
    """Reintentos automáticos para esta petición."""
    headers: Dict[str, str]
    """Cabeceras extra."""
