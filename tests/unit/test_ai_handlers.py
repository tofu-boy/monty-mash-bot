# tests/test_ai_handlers.py
import json
import pytest
from unittest.mock import patch, AsyncMock, ANY
from ai_handlers import GeminiHandler, genai
from ai_interfaces import MashCategoriesResponse, GameSummaryResponse, Category

# Mark all tests in this file as async
pytestmark = pytest.mark.asyncio

@pytest.fixture
def mock_genai_configure():
    """Fixture to mock the genai.configure call."""
    with patch('ai_handlers.genai.configure') as mock_configure:
        yield mock_configure

@pytest.fixture
def mock_generative_model():
    """Fixture to mock the genai.GenerativeModel and its async method."""
    with patch('ai_handlers.genai.GenerativeModel') as mock_model_class:
        mock_model_instance = AsyncMock()
        mock_model_class.return_value = mock_model_instance
        yield mock_model_instance

def test_gemini_handler_init(mock_genai_configure, mock_generative_model):
    """Test that the GeminiHandler initializes correctly."""
    api_key = "test-api-key"
    handler = GeminiHandler(api_key=api_key)
    
    mock_genai_configure.assert_called_once_with(api_key=api_key)
    assert isinstance(handler.model, AsyncMock)

async def test_get_mash_categories(mock_generative_model):
    """Test the get_mash_categories method."""
    # 1. Setup
    handler = GeminiHandler(api_key="test-key")
    
    mock_response_data = {
        "mash_choices": ["Mansion", "Apartment", "Shack", "House"],
        "categories": [{"name": "Partner", "values": ["Doctor", "Lawyer", "Artist", "Chef"]}]
    }
    mock_response = AsyncMock()
    mock_response.text = json.dumps(mock_response_data)
    mock_generative_model.generate_content_async.return_value = mock_response

    # 2. Execute
    theme = "classic"
    result = await handler.get_mash_categories(theme)

    # 3. Assert
    mock_generative_model.generate_content_async.assert_awaited_once()
    # We can use ANY for the config object to simplify the test
    call_args, call_kwargs = mock_generative_model.generate_content_async.call_args
    assert f"'{theme}' theme" in call_args[0] # Check that the theme is in the prompt
    assert "generation_config" in call_kwargs

    assert isinstance(result, MashCategoriesResponse)
    assert result.mash_choices == mock_response_data["mash_choices"]
    assert len(result.categories) == 1
    assert result.categories[0].name == "Partner"

async def test_get_game_summary(mock_generative_model):
    """Test the get_game_summary method."""
    # 1. Setup
    handler = GeminiHandler(api_key="test-key")
    mock_response_data = {"summary": "A fantastic future awaits!"}
    mock_response = AsyncMock()
    mock_response.text = json.dumps(mock_response_data)
    mock_generative_model.generate_content_async.return_value = mock_response

    # 2. Execute
    game_results = {"Partner": "A rockstar", "Car": "A unicycle"}
    result = await handler.get_game_summary(game_results)

    # 3. Assert
    mock_generative_model.generate_content_async.assert_awaited_once()
    assert isinstance(result, GameSummaryResponse)
    assert result.summary == mock_response_data["summary"]