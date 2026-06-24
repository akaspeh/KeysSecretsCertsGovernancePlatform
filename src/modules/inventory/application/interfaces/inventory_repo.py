from abc import ABC, abstractmethod

from modules.inventory.domain.resource import Resource

class InventoryRepository(ABC):
    """
    Inventory repository abstraction.

    Infrastructure implements persistence.
    """

    @abstractmethod
    def upsert(self, resource: Resource) -> None:
        raise NotImplementedError

    @abstractmethod
    def list_all(self) -> list[Resource]:
        raise NotImplementedError

    @abstractmethod
    def delete_missing(self, existing_ids: set[str]) -> None:
        raise NotImplementedError