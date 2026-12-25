from time import perf_counter

from openai import OpenAI

from argus.domain.model import ModelRequest, ModelResponse
from argus.settings import Settings


class OpenAICompatibleModel:

    def __init__(self, settings: Settings) -> None:

        self._settings = settings

        self._client = OpenAI(
            base_url="http://127.0.0.1:11434/v1",
            api_key="ollama",
            timeout=settings.llm_timeout,
            max_retries=0,
        )

    def generate(
        self,
        request: ModelRequest,
    ) -> ModelResponse:

        start_time = perf_counter()

        response = self._client.chat.completions.create(
            model=self._settings.llm_model,
            messages=[
                {
                    "role": "system",
                    "content": request.system_prompt,
                },
                {
                    "role": "user",
                    "content": request.user_prompt,
                },
            ],
            temperature=self._settings.llm_temperature,
            max_tokens=self._settings.llm_max_tokens,
        )

        latency_ms = (perf_counter() - start_time) * 1000

        if not response.choices:
            raise RuntimeError("Model returned no choices.")

        choice = response.choices[0]

        if choice.finish_reason == "length":
            raise RuntimeError("Model response was truncated.")

        content = choice.message.content

        if not content or not content.strip():
            raise RuntimeError("Model returned an empty response.")

        usage = response.usage

        return ModelResponse(
            content=content.strip(),
            model=response.model,
            input_tokens=usage.prompt_tokens if usage else 0,
            output_tokens=usage.completion_tokens if usage else 0,
            latency_ms=round(latency_ms, 2),
        )

    def close(self) -> None:
        self._client.close()
