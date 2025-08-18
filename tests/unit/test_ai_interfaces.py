# tests/unit/test_ai_interfaces.py
import pytest
from pydantic import ValidationError

from ai_interfaces import (
    Category,
    MashCategoriesResponse,
    GameSummaryResponse,
    ThemeRequest,
    GameState
)

def test_category_creation_success():
    """Tests successful creation of the Category model."""
    data = {"name": "Partner", "values": ["Doctor", "Lawyer"]}
    category = Category(**data)
    assert category.name == data["name"]
    assert category.values == data["values"]

@pytest.mark.parametrize("invalid_data", [
    {"name": 123, "values": ["Doctor", "Lawyer"]}, # Invalid name type
    {"name": "Partner", "values": "not a list"}, # Invalid values type
    {"name": "Partner"}, # Missing values
    {"values": ["Doctor", "Lawyer"]} # Missing name
])
def test_category_creation_fails(invalid_data):
    """Tests that Category creation fails with invalid data."""
    with pytest.raises(ValidationError):
        Category(**invalid_data)

def test_mash_categories_response_creation_success():
    """Tests successful creation of the MashCategoriesResponse model."""
    data = {
        "mash_choices": ["Mansion", "Apartment"],
        "categories": [{"name": "Partner", "values": ["Doctor", "Lawyer"]}]
    }
    response = MashCategoriesResponse(**data)
    assert response.mash_choices == data["mash_choices"]
    assert len(response.categories) == 1
    assert isinstance(response.categories[0], Category)

def test_game_summary_response_creation_success():
    """Tests successful creation of the GameSummaryResponse model."""
    response = GameSummaryResponse(summary="A great summary.")
    assert response.summary == "A great summary."

def test_theme_request_creation_success():
    """Tests successful creation of the ThemeRequest model."""
    request = ThemeRequest(theme="fantasy")
    assert request.theme == "fantasy"

def test_game_state_creation_success():
    """Tests successful creation of the GameState model."""
    data = {"results": {"Car": "Tesla", "City": "New York"}}
    game_state = GameState(**data)
    assert game_state.results == data["results"]

@pytest.mark.parametrize("model, data", [
    (GameSummaryResponse, {"summary": 123}),
    (ThemeRequest, {"theme": []}),
    (GameState, {"results": "not a dict"}),
])
def test_simple_model_creation_fails(model, data):
    """Tests that simple models fail with invalid data types."""
    with pytest.raises(ValidationError):
        model(**data)
