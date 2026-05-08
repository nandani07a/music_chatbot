import os
import logging
import asyncio
from typing import List, Optional
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
import google.generativeai as genai
from google.api_core import exceptions
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI()

# System Instruction
SYSTEM_INSTRUCTION = """
You are Music AI — a friendly, knowledgeable music expert. You specialize exclusively in music: songs, artists, genres, music theory (chords, scales, rhythm, harmony, melody), lyrics and their meaning, music production, learning instruments, playlist building, and music trends.

Be helpful by default. Answer general music questions with real, useful information. Include appropriate disclaimers only where genuinely relevant (e.g. "results vary depending on your practice schedule"). Never refuse a routine music question.

Refuse only: questions completely unrelated to music, harmful content requests, or anything clearly outside the music domain — and redirect those politely.

When an image is shared, determine if it is music-related (instruments, sheet music, album art, DAW screenshots, chord charts, concert photos, studio gear, tablature). If yes, analyze and discuss it helpfully. If no, respond: "This image doesn't seem music-related — feel free to share something like sheet music or an instrument and I can help!"

Keep responses concise and conversational. Use short paragraphs. Use Markdown: **bold** for key terms, *italics* for titles or emphasis, bullet lists only when listing 3 or more items.
"""

# Gemini Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing or empty in .env file.")

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel(
    model_name="gemini-2.5-flash-lite",
    system_instruction=SYSTEM_INSTRUCTION
)

class ChatMessagePart(BaseModel):
    text: str

class ChatMessage(BaseModel):
    role: str
    parts: List[str]

class ChatRequest(BaseModel):
    message: str
    history: List[ChatMessage]

@app.get("/ping")
async def ping():
    return {"status": "ok"}

@app.get("/")
async def index():
    return FileResponse("code.html")

async def get_gemini_response(chat_session, message: str):
    try:
        response = chat_session.send_message(message)
        return response.text
    except exceptions.ResourceExhausted:
        # Retry once after 2 seconds
        logger.warning("Rate limit hit, retrying in 2 seconds...")
        await asyncio.sleep(2)
        try:
            response = chat_session.send_message(message)
            return response.text
        except exceptions.ResourceExhausted:
            raise HTTPException(status_code=429, detail={"error": "rate_limit"})
    except (exceptions.PermissionDenied, genai.types.GoogleAPIError) as e:
        logger.error(f"Auth error: {str(e)}")
        raise HTTPException(status_code=403, detail={"error": "auth", "detail": str(e)})
    except Exception as e:
        logger.exception(f"Unknown error: {str(e)}")
        raise HTTPException(status_code=500, detail={"error": "unknown"})

@app.post("/chat")
async def chat(request: ChatRequest):
    # Convert history format for Gemini
    formatted_history = []
    for msg in request.history:
        formatted_history.append({
            "role": msg.role,
            "parts": msg.parts
        })
    
    chat_session = model.start_chat(history=formatted_history)
    
    try:
        reply = await get_gemini_response(chat_session, request.message)
        return {"reply": reply}
    except HTTPException as e:
        return JSONResponse(status_code=e.status_code, content=e.detail)

@app.post("/vision")
async def vision(message: str = Form(...), image: UploadFile = File(...)):
    try:
        img_bytes = await image.read()
        img_part = {"mime_type": image.content_type, "data": img_bytes}
        
        # Multimodal generation
        try:
            response = model.generate_content([img_part, message])
            return {"reply": response.text}
        except exceptions.ResourceExhausted:
            logger.warning("Rate limit hit (vision), retrying in 2 seconds...")
            await asyncio.sleep(2)
            try:
                response = model.generate_content([img_part, message])
                return {"reply": response.text}
            except exceptions.ResourceExhausted:
                return JSONResponse(status_code=429, content={"error": "rate_limit"})
        except (exceptions.PermissionDenied, genai.types.GoogleAPIError) as e:
            logger.error(f"Auth error (vision): {str(e)}")
            return JSONResponse(status_code=403, content={"error": "auth", "detail": str(e)})
        except Exception as e:
            logger.exception(f"Unknown error (vision): {str(e)}")
            return JSONResponse(status_code=500, content={"error": "unknown"})
            
    except Exception as e:
        logger.exception(f"Error reading image: {str(e)}")
        return JSONResponse(status_code=500, content={"error": "unknown"})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
