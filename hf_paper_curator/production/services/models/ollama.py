from typing import Mapping

import httpx

from ...config import Settings
from .base import BaseModelProvider


class OllamaModelProvider(BaseModelProvider):
    """Minimal Ollama-backed provider for the HF production track."""

    def __init__(self, settings: Settings):
        self.settings = settings

    async def health_check(self) -> Mapping[str, str]:
        url = f"{self.settings.ollama.host}/api/tags"
        try:
            async with httpx.AsyncClient(timeout=self.settings.ollama.timeout_seconds) as client:
                response = await client.get(url)
                response.raise_for_status()
            return {"status": "healthy", "message": "Ollama reachable"}
        except Exception as exc:
            return {"status": "unhealthy", "message": str(exc)}

    async def generate_structured_output(self, prompt: str) -> Mapping[str, object]:
        return {
            "provider": "ollama",
            "model": self.settings.ollama.analysis_model,
            "status": "not_implemented",
            "prompt_preview": prompt[:200],
        }
