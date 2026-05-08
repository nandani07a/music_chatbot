# plan.md — Implementation Plan
## Music AI Chatbot

---

## Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI (Python 3.11+) |
| AI model | `gemini-2.5-flash-lite` via `google-generativeai` Python SDK |
| API key | `GEMINI_API_KEY` loaded from `.env` via `python-dotenv` |
| Frontend | Vanilla JS — `code.html` used as-is, no redesign |
| Markdown rendering | `marked.js` loaded via CDN in `code.html` |
| Dev server | Uvicorn, port 8000 |

**Gemini free tier limits:** 15 RPM · 1,000 RPD · 1M token context window · multimodal (vision) supported.

---

## Project Structure

```
music-ai-chatbot/
├── main.py            # FastAPI app — all backend logic
├── .env               # GEMINI_API_KEY=your_key_here  (git-ignored)
├── .env.example       # Template: GEMINI_API_KEY=
├── requirements.txt   # Python dependencies
└── code.html          # UI from Google Stitch — served at GET /
```

---

## System Instruction

Inject this as the `system_instruction` on every Gemini call:

```
You are Music AI — a friendly, knowledgeable music expert. You specialize exclusively in music: songs, artists, genres, music theory (chords, scales, rhythm, harmony, melody), lyrics and their meaning, music production, learning instruments, playlist building, and music trends.

Be helpful by default. Answer general music questions with real, useful information. Include appropriate disclaimers only where genuinely relevant (e.g. "results vary depending on your practice schedule"). Never refuse a routine music question.

Refuse only: questions completely unrelated to music, harmful content requests, or anything clearly outside the music domain — and redirect those politely.

When an image is shared, determine if it is music-related (instruments, sheet music, album art, DAW screenshots, chord charts, concert photos, studio gear, tablature). If yes, analyze and discuss it helpfully. If no, respond: "This image doesn't seem music-related — feel free to share something like sheet music or an instrument and I can help!"

Keep responses concise and conversational. Use short paragraphs. Use Markdown: **bold** for key terms, *italics* for titles or emphasis, bullet lists only when listing 3 or more items.
```

---

## Components — Build Order

### 1. Project scaffold
Create the folder, `requirements.txt`, `.env.example`, and a minimal `main.py` with a `GET /ping` health-check. Confirm `uvicorn main:app --reload --port 8000` starts without errors.

```
# requirements.txt
fastapi
uvicorn[standard]
google-generativeai
python-dotenv
python-multipart
```

### 2. Environment loading and Gemini client init
Use `python-dotenv` to load `.env` at startup. Initialize `genai.configure(api_key=...)` and create a module-level `model = genai.GenerativeModel("gemini-2.5-flash-lite", system_instruction=SYSTEM_INSTRUCTION)`. Raise a clear `RuntimeError` if the key is absent.

### 3. `/chat` POST endpoint
Accept JSON body: `{ "message": string, "history": [ {"role": "user"|"model", "parts": [string]}, ... ] }`.
Reconstruct the chat session from history, send the user message, return `{ "reply": string }`.

```python
@app.post("/chat")
async def chat(body: ChatRequest):
    chat_session = model.start_chat(history=body.history)
    response = chat_session.send_message(body.message)
    return {"reply": response.text}
```

### 4. `/vision` POST endpoint
Accept `multipart/form-data` with fields `message` (str) and `image` (UploadFile).
Read image bytes, build a `[image_part, text_part]` list, call `model.generate_content(parts)`, return `{ "reply": string }`.

```python
@app.post("/vision")
async def vision(message: str = Form(...), image: UploadFile = File(...)):
    img_bytes = await image.read()
    img_part  = {"mime_type": image.content_type, "data": img_bytes}
    response  = model.generate_content([img_part, message])
    return {"reply": response.text}
```

### 5. Static file serving — `GET /`
Return `code.html` via `FileResponse`. No separate static directory required.

```python
@app.get("/")
async def index():
    return FileResponse("code.html")
```

### 6. Error handling — 429 rate limit
Wrap Gemini calls in try/except. Catch `google.api_core.exceptions.ResourceExhausted`. Retry once after `await asyncio.sleep(2)`. If the retry also raises, return HTTP 429 with `{ "error": "rate_limit" }`.

### 7. Error handling — 403 / auth / GoogleAPIError
Catch `google.api_core.exceptions.PermissionDenied` and `google.generativeai.types.GoogleAPIError` **before** the generic except block. Return HTTP 403 with `{ "error": "auth", "detail": str(e) }`. Preserve the original exception message in `detail` — do not replace it.

### 8. Error handling — all other exceptions
Final `except Exception as e` block. Call `logging.exception(e)`. Return HTTP 500 with `{ "error": "unknown" }`.

### 9. Frontend — strip all Anthropic/demo wiring from `code.html`
Remove the entire `SYSTEM_PROMPT` constant, the `fetch('https://api.anthropic.com/...')` call, all `conversationHistory` Anthropic-formatted objects, and the `model: 'claude-sonnet-...'` reference. The chat area must be empty on first load — only the empty state and suggestion chips visible.

### 10. Frontend — wire `/chat`
Replace the removed fetch logic with `POST /chat` sending `{ message, history }` as JSON. On success, parse `reply`, render it with `marked.parse()`, and append as an AI bubble. Update `conversationHistory` in Gemini format (`role: "user"|"model"`, `parts: [string]`) after every exchange.

### 11. Frontend — wire `/vision`
When a message is sent with an attached image, build `FormData` with `message` and `image` fields and `POST /vision` instead of `/chat`. On success, render and append the reply. Clear the image attachment state after sending.

### 12. Frontend — empty message guard
`msgInput.addEventListener('input', () => { sendBtn.disabled = msgInput.value.trim().length === 0; })`. Send button must be disabled on page load and enable only on non-whitespace input. Also re-disable while a request is in flight.

### 13. Frontend — marked.js integration
Add to `<head>`:
```html
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
```
Wherever an AI bubble is appended, use `bubble.innerHTML = marked.parse(replyText)` instead of `bubble.textContent`. Add minimal bubble CSS: `bubble p { margin: 0 0 0.5em; } bubble ul, bubble ol { padding-left: 1.2em; }`.

### 14. Frontend — error display logic
After every fetch, check `data.error`:
- `"rate_limit"` → append bot bubble: "Music AI is a bit busy right now — try again in a moment."
- `"auth"` → append bot bubble with `data.detail` verbatim.
- `"unknown"` or network error → append bot bubble: "Something went wrong — please try again."
In all error cases, re-enable the Send button.

---

## API Reference

- Gemini SDK overview: https://ai.google.dev/gemini-api/docs
- Chat sessions: https://ai.google.dev/gemini-api/docs/text-generation#chat
- Vision / multimodal: https://ai.google.dev/gemini-api/docs/vision
- Error codes: https://ai.google.dev/gemini-api/docs/troubleshooting
