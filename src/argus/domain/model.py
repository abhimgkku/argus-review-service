from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True, slots=True)
class ModelRequest:

    system_prompt: str
    user_prompt: str


@dataclass(frozen=True, slots=True)
class ModelResponse:

    content: str
    model: str

    input_tokens: int = 0
    output_tokens: int = 0
    latency_ms: float = 0.0

    @property
    def total_tokens(self) -> int:
        return self.input_tokens + self.output_tokens


class LanguageModel(Protocol):

    def generate(
        self,
        request: ModelRequest,
    ) -> ModelResponse:
        ...
