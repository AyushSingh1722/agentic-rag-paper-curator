from abc import ABC, abstractmethod
from typing import Mapping


class BaseModelProvider(ABC):
    """Interface for HF model providers."""

    @abstractmethod
    async def health_check(self) -> Mapping[str, str]:
        """Return provider health metadata."""

    @abstractmethod
    async def generate_structured_output(self, prompt: str) -> Mapping[str, object]:
        """Generate structured analysis output for a prompt."""
