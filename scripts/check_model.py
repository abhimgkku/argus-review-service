from argus.adapters.openai_compatible_model import (
    OpenAICompatibleModel,
)
from argus.dependencies import create_language_model
from argus.domain.model import ModelRequest
from argus.settings import Settings


def main() -> None:

    settings = Settings()

    model = create_language_model(settings)

    request = ModelRequest(
        system_prompt=(
            "You are a senior Python code reviewer. "
            "Identify correctness bugs and suggest fixes."
        ),
        user_prompt="""
        Review the following Python function:

        def calculate_average(numbers):
            return sum(numbers) / len(numbers)

        Explain the defect and suggest a correction.
        """,
    )

    try:
        response = model.generate(request)

        print("\nMODEL")
        print(response.model)

        print("\nREVIEW")
        print(response.content)

        print("\nINFERENCE METRICS")
        print(f"Input tokens  : {response.input_tokens}")
        print(f"Output tokens : {response.output_tokens}")
        print(f"Total tokens  : {response.total_tokens}")
        print(f"Latency       : {response.latency_ms} ms")

    finally:
        if isinstance(model, OpenAICompatibleModel):
            model.close()


if __name__ == "__main__":
    main()
