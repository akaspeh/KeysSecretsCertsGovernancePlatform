from abc import ABC, abstractmethod
from typing import Iterable

from modules.inventory.domain.resource import Resource


class BaseProvider(ABC):
    """
    External system adapter.
    """

    @abstractmethod
    def collect(self) -> Iterable[Resource]:
        raise NotImplementedError