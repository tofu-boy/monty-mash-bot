# main.py
from fastapi import FastAPI, HTTPException, APIRouter
import os
from dotenv import load_dotenv

# Import the interface and handlers
from ai_interfaces import (
    AIChatCompletion,
    ThemeRequest,
    GameState,
    MashCategoriesResponse,
    GameSummaryResponse
)
from ai_handlers import GeminiHandler, OllamaHandler


load_dotenv()

app = FastAPI()
router = APIRouter()

# Global variable to hold the chosen AI handler instance
ai_handler: AIChatCompletion

@app.on_event("startup") # DeprecationWarning: on_event is deprecated, use lifespan event handlers instead.
async def startup_event():
    """
    This function is executed once when the app starts.
    It handles the provider selection and setup.
    """
    global ai_handler # pylint: disable=W0603
    ai_provider = os.getenv("AI_PROVIDER", "OLLAMA").upper() # pylint: disable=W0603

    if ai_provider == "GEMINI":
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY must be set for Gemini provider.")
        ai_handler = GeminiHandler(api_key=api_key)
    elif ai_provider == "OLLAMA": 
        model_name = os.getenv("OLLAMA_MODEL", "tinyllama")
        ollama_url = os.getenv("OLLAMA_URL", "http://localhost:11434")
        ai_handler = OllamaHandler(model_name=model_name, url=ollama_url)
    else:
        raise ValueError(f"Unsupported AI_PROVIDER: {ai_provider}")
    
    print(f"Using {ai_provider} as the AI provider.")
    
@app.post("/categories", response_model=MashCategoriesResponse)
async def get_mash_categories(request: ThemeRequest):
    try:
        return await ai_handler.get_mash_categories(request.theme)
    except Exception as e:
        # We can add more specific exception handling here if needed
        print(f"Error in /categories endpoint: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate categories.")

@app.post("/summary", response_model=GameSummaryResponse)
async def get_game_summary(request: GameState):
    try:
        return await ai_handler.get_game_summary(request.results)
    except Exception as e:
        print(f"Error in /summary endpoint: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate summary.")
    
