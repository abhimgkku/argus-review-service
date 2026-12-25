from argus.adapters.fake_model import FakeModel
from argus.adapters.openai_compatible_model import (
    OpenAICompatibleModel,
)
from argus.domain.model import LanguageModel
from argus.settings import Settings


def create_language_model(
    settings: Settings,
) -> LanguageModel:

    if settings.llm_provider == "fake":
        return FakeModel()

    if settings.llm_provider == "ollama":
        return OpenAICompatibleModel(settings)

    raise ValueError(
        f"Unsupported model provider: {settings.llm_provider}"
    )
