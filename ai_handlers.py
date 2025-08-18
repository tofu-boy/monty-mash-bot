# ai_handlers.py
import json
from typing import Dict, List, Any

# Assuming ai_interfaces.py is in the same directory
from ai_interfaces import AIChatCompletion, MashCategoriesResponse, GameSummaryResponse
import google.generativeai as genai
import ollama

class GeminiHandler(AIChatCompletion):
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    async def get_mash_categories(self, theme: str) -> MashCategoriesResponse:
        prompt = f"Generate MASH game categories and choices for a {theme} theme. The output should be a JSON object with 'mash_choices' (list of 'Mansion', 'Apartment', 'Shack', 'House') and 'categories' (a dictionary where keys are category names and values are lists of 4 choices). The response should only contain the JSON object."
        response = await self.model.generate_content_async(prompt)
        # We'll use the async version for better FastAPI performance
        data = json.loads(response.text.strip())
        return MashCategoriesResponse(**data)

    async def get_game_summary(self, results: Dict[str, str]) -> GameSummaryResponse:
        results_text = " ".join([f"You will have {value} for {key}." for key, value in results.items()])
        prompt = f"Based on these MASH game results: {results_text}, write a creative, fun summary of this person's future. The summary should be a single paragraph."
        response = await self.model.generate_content_async(prompt)
        return GameSummaryResponse(summary=response.text)

class OllamaHandler(AIChatCompletion):
    def __init__(self, model_name: str, url: str):
        self.client = ollama.Client(host=url)
        self.model_name = model_name
        # Note: In a real-world scenario, you'd handle model pulling here
        # or as a pre-startup task in the Dockerfile.

    async def get_mash_categories(self, theme: str) -> MashCategoriesResponse:
        prompt = f"Generate MASH game categories and choices for a {theme} theme. The output should be a JSON object with 'mash_choices' (list of 'Mansion', 'Apartment', 'Shack', 'House') and 'categories' (a dictionary where keys are category names and values are lists of 4 choices). The response should only contain the JSON object."
        response = self.client.generate(model=self.model_name, prompt=prompt)
        data = json.loads(response['response'].strip())
        return MashCategoriesResponse(**data)

    async def get_game_summary(self, results: Dict[str, str]) -> GameSummaryResponse:
        results_text = " ".join([f"You will have {value} for {key}." for key, value in results.items()])
        prompt = f"Based on these MASH game results: {results_text}, write a creative, fun summary of this person's future. The summary should be a single paragraph."
        response = self.client.generate(model=self.model_name, prompt=prompt)
        return GameSummaryResponse(summary=response['response'])