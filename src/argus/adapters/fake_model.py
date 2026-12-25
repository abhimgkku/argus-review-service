from argus.domain.model import ModelRequest, ModelResponse


class FakeModel:

    def __init__(
        self,
        response: str = "No issues found.",
    ) -> None:

        self._response = response
        self.requests: list[ModelRequest] = []

    def generate(
        self,
        request: ModelRequest,
    ) -> ModelResponse:

        self.requests.append(request)

        return ModelResponse(
            content=self._response,
            model="fake-model",
            input_tokens=0,
            output_tokens=0,
            latency_ms=0.0,
        )
