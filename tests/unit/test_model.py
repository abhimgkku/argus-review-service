from argus.adapters.fake_model import FakeModel
from argus.dependencies import create_language_model
from argus.domain.model import ModelRequest
from argus.settings import Settings


def test_fake_model_returns_expected_response():

    model = FakeModel(response="Bug detected")

    request = ModelRequest(
        system_prompt="You are a code reviewer.",
        user_prompt="Review this function.",
    )

    response = model.generate(request)

    assert response.content == "Bug detected"
    assert response.model == "fake-model"
    assert response.total_tokens == 0


def test_fake_model_records_requests():

    model = FakeModel()

    request = ModelRequest(
        system_prompt="Review code.",
        user_prompt="print('hello')",
    )

    model.generate(request)

    assert len(model.requests) == 1
    assert model.requests[0] == request


def test_factory_creates_fake_model():

    settings = Settings(llm_provider="fake")

    model = create_language_model(settings)

    assert isinstance(model, FakeModel)
