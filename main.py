# main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
import os
from dotenv import load_dotenv
import uvicorn
# Import the interface and handlers
from ai_interfaces import (
    AIChatCompletion,
    ThemeRequest,
    GameState,
    MashCategoriesResponse,
    GameSummaryResponse
)
from ai_handlers import GeminiHandler

load_dotenv()


ai_handler: AIChatCompletion

@asynccontextmanager
async def lifespan(app: FastAPI):
    global ai_handler
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY must be set for Gemini provider.")
    ai_handler = GeminiHandler(api_key=api_key)
    
    yield
    
    # TODO add shutdown code if needed

app = FastAPI(lifespan=lifespan)

@app.post("/categories", response_model=MashCategoriesResponse)
async def get_mash_categories(request: ThemeRequest):
    try:
        return await ai_handler.get_mash_categories(request.theme)
    except Exception as e:
        print(f"Error in /categories endpoint: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate categories.")

@app.post("/summary", response_model=GameSummaryResponse)
async def get_game_summary(request: GameState):
    try:
        return await ai_handler.get_game_summary(request.results)
    except Exception as e:
        print(f"Error in /summary endpoint: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate summary.")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)