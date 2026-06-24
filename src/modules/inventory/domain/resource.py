from dataclasses import dataclass
from datetime import datetime
from typing import Any

from modules.inventory.domain.resource_type import ResourceType


@dataclass(frozen=True)
class Resource:
    """
    Core domain entity representing any discovered asset.
    """

    id: str
    name: str
    type: ResourceType
    provider: str

    metadata: dict[str, Any]

    created_at: datetime
    updated_at: datetime