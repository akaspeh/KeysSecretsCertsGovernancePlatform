from modules.inventory.application.interfaces.inventory_repo import InventoryRepository
from modules.inventory.application.interfaces.provider_adapter import BaseProvider


class SyncInventoryUseCase:
    """
    Main application use case:

    - collects resources from providers
    - persists them
    - removes stale resources
    """

    def __init__(
        self,
        providers: list[BaseProvider],
        repository: InventoryRepository,
    ) -> None:
        self._providers = providers
        self._repository = repository

    def execute(self) -> None:
        seen_ids: set[str] = set()

        for provider in self._providers:
            for resource in provider.collect():
                self._repository.upsert(resource)
                seen_ids.add(resource.id)

        self._repository.delete_missing(seen_ids)