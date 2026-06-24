from modules.inventory.application.dto.resource import ResourceDTO
from modules.inventory.domain.resource import Resource


class ResourceMapper:
    """
    Maps between domain and DTO models.
    """

    @staticmethod
    def to_dto(resource: Resource) -> ResourceDTO:
        return ResourceDTO(
            id=resource.id,
            name=resource.name,
            type=resource.type,
            provider=resource.provider,
            metadata=resource.metadata,
            created_at=resource.created_at,
            updated_at=resource.updated_at,
        )

    @staticmethod
    def to_domain(resource: ResourceDTO) -> Resource:
        return Resource(
            id=resource.id,
            name=resource.name,
            type=resource.type,
            provider=resource.provider,
            metadata=resource.metadata,
            created_at=resource.created_at,
            updated_at=resource.updated_at,
        )