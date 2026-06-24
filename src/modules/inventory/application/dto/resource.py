from dataclasses import dataclass
from datetime import datetime
from typing import Any

from modules.inventory.domain.resource_type import ResourceType

@dataclass
class ResourceDTO:
    """
    Transport object for external layers.
    """

    id: str
    name: str
    type: ResourceType
    provider: str
    metadata: dict[str, Any]
    created_at: datetime
    updated_at: datetime