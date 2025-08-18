# ai_interfaces.py
from abc import ABC, abstractmethod
from pydantic import BaseModel
from typing import Dict, List, Any

class MashCategoriesResponse(BaseModel):
    mash_choices: List[str]
    categories: Dict[str, List[str]]

class GameSummaryResponse(BaseModel):
    summary: str

class ThemeRequest(BaseModel):
    theme: str

class GameState(BaseModel):
    results: Dict[str, str]

class AIChatCompletion(ABC):
    """
    Abstract base class for AI chat completion services.
    """
    @abstractmethod
    async def get_mash_categories(self, theme: str) -> MashCategoriesResponse:
        """
        Generates MASH categories and choices based on a theme.
        """
        pass

    @abstractmethod
    async def get_game_summary(self, results: Dict[str, str]) -> GameSummaryResponse:
        """
        Generates a creative summary of the game results.
        """
        pass