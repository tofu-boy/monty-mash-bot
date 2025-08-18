# ai_handlers.py
import json
from typing import Dict, List, Any
import asyncio
# Assuming ai_interfaces.py is in the same directory
from ai_interfaces import AIChatCompletion, MashCategoriesResponse, GameSummaryResponse
import google.generativeai as genai

class GeminiHandler(AIChatCompletion):
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    async def get_mash_categories(self, theme: str) -> MashCategoriesResponse:
        """
        Generates MASH categories and choices based on a theme.
        """
        # Define the JSON schema for the response
        mash_schema = {
            "type": "object",
            "properties": {
                "mash_choices": {
                    "type": "array",
                    "items": {"type": "string"}
                },
                "categories": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "name": {"type": "string"},
                            "values": {
                                "type": "array",
                                "items": {"type": "string"}
                            }
                        },
                        "required": ["name", "values"]
                    }
                }
            },
            "required": ["mash_choices", "categories"]
        }

        generation_config = genai.types.GenerationConfig(
            response_mime_type="application/json",
            response_schema=mash_schema,
        )
        prompt = f"Generate MASH game categories and choices for a '{theme}' theme. The 'mash_choices' must be 'Mansion', 'Apartment', 'Shack', 'House'."
        response = await self.model.generate_content_async(prompt, generation_config=generation_config)
        
        data = json.loads(response.text)
        print(data)
        return MashCategoriesResponse(**data)

    async def get_game_summary(self, results: Dict[str, str]) -> GameSummaryResponse:
        summary_schema = {
            "type": "object",
            "properties": {
                "summary": {
                    "type": "string",
                    "description": "A creative, fun summary of the person's future based on the MASH results. It should be a single paragraph."
                }
            },
            "required": ["summary"]
        }

        generation_config = genai.types.GenerationConfig(
            response_mime_type="application/json",
            response_schema=summary_schema,
        )

        results_text = " ".join([f"You will have {value} for {key}." for key, value in results.items()])
        prompt = f"Based on these MASH game results: {results_text}, write a creative, fun summary of this person's future. The summary should be a single paragraph."
        response = await self.model.generate_content_async(prompt, generation_config=generation_config)
        data = json.loads(response.text)
        return GameSummaryResponse(**data)