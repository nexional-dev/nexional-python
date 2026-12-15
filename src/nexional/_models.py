from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class NexionalModel(BaseModel):
    """Base de los modelos de respuesta. Acepta campos nuevos que la API añada en el futuro."""

    model_config = ConfigDict(extra="allow", populate_by_name=True, protected_namespaces=())

    def to_dict(self) -> dict:  # type: ignore[type-arg]
        """El modelo como diccionario JSON, con los nombres de campo de la API."""
        return self.model_dump(mode="json", by_alias=True, exclude_unset=True)
