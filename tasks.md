# tasks.md — Build Tasks
## Music AI Chatbot

Execute these tasks in order. Each task must be fully complete and verified before moving to the next.

---

**Task 1 — Scaffold the project**
Create `main.py`, `requirements.txt` (fastapi, uvicorn[standard], google-generativeai, python-dotenv, python-multipart), and `.env.example` containing the single line `GEMINI_API_KEY=`. Confirm the app starts with `uvicorn main:app --reload --port 8000` and `GET /ping` returns `{"status": "ok"}`.

**Task 2 — Load `GEMINI_API_KEY` from `.env` and initialize Gemini**
Use `python-dotenv` to load `.env` at startup. Call `genai.configure(api_key=os.getenv("GEMINI_API_KEY"))` and create a module-level `GenerativeModel` for `gemini-2.5-flash-lite` with the music-specialist system instruction from `plan.md`. Raise a `RuntimeError` with a clear message if the key is missing or empty.

**Task 3 — Implement `POST /chat`**
Accept JSON `{ "message": string, "history": array }`. Reconstruct the chat session from `history` using `model.start_chat(history=...)`, call `chat_session.send_message(message)`, and return `{ "reply": response.text }`.

**Task 4 — Implement `POST /vision`**
Accept `multipart/form-data` with a `message` string field and an `image` file upload. Read the image bytes and content type, build the multimodal parts list `[{"mime_type": ..., "data": ...}, message_text]`, call `model.generate_content(parts)`, and return `{ "reply": response.text }`.

**Task 5 — Serve `code.html` at `GET /`**
Add a `GET /` route that returns `code.html` via `FileResponse`. Verify that visiting `http://localhost:8000` in a browser renders the Music AI UI correctly with no errors in the browser console.

**Task 6 — Add 429 rate-limit handling to both endpoints**
In both `/chat` and `/vision`, catch `google.api_core.exceptions.ResourceExhausted`. Retry the Gemini call exactly once after `await asyncio.sleep(2)`. If the retry also raises `ResourceExhausted`, return HTTP 429 with `{ "error": "rate_limit" }`. Do not retry a third time.

**Task 7 — Add 403 / auth / GoogleAPIError handling to both endpoints**
In both endpoints, add a separate `except` clause (before the generic one) that catches `google.api_core.exceptions.PermissionDenied` and `google.generativeai.types.GoogleAPIError`. Return HTTP 403 with `{ "error": "auth", "detail": str(e) }`. The original exception message must be preserved in `detail` exactly as raised — never replace it with a generic string.

**Task 8 — Add generic exception handling to both endpoints**
Add a final `except Exception as e` block in both endpoints. Log the full traceback with `logging.exception(e)` and return HTTP 500 with `{ "error": "unknown" }`.

**Task 9 — Strip all demo/Anthropic wiring from `code.html`**
Remove: the `SYSTEM_PROMPT` constant, the `fetch('https://api.anthropic.com/...')` call, all Anthropic-formatted `conversationHistory` entries, the `model: 'claude-sonnet-...'` reference, and any hardcoded sample messages or fake chat bubbles. The chat area must display only the empty state and suggestion chips on first load.

**Task 10 — Wire frontend text chat to `POST /chat`**
Replace the removed fetch logic with a `fetch('/chat', { method: 'POST', ... })` call sending `{ message, history }` as JSON. On a successful response, read `data.reply` and append it as an AI bubble. Maintain `conversationHistory` in Gemini format — `{ role: "user"|"model", parts: [string] }` — and update it after every exchange so multi-turn context works.

**Task 11 — Wire frontend image upload to `POST /vision`**
When the user sends with an image attached, build a `FormData` object with `message` and `image` fields and send to `POST /vision` instead of `/chat`. On success, append the reply bubble as normal. After sending, clear the image preview, the stored file reference, and the `attachedImageBase64` state.

**Task 12 — Enforce the empty message guard**
Add `msgInput.addEventListener('input', () => { sendBtn.disabled = msgInput.value.trim().length === 0; })` in `code.html`. The Send button must be `disabled` on page load and must also be disabled while a request is in flight. Re-enable it (only if input is non-empty) when the response or error arrives.

**Task 13 — Integrate `marked.js` for Markdown rendering**
Add `<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>` in the `<head>` of `code.html`. Everywhere an AI reply bubble is created, set `bubble.innerHTML = marked.parse(replyText)` instead of `bubble.textContent = replyText`. Add scoped CSS so bubble paragraphs, lists, and bold/italic text render cleanly inside the existing bubble styles. Verify that a response with `**bold**` and a bullet list shows formatted HTML — not raw symbols.

**Task 14 — Implement frontend error display for all error types**
After every fetch to `/chat` or `/vision`, inspect `data.error` in the JSON response (or catch a network-level exception). Map each case to a chat bubble: `"rate_limit"` → "Music AI is a bit busy right now — try again in a moment." · `"auth"` → render `data.detail` verbatim so students can see the exact API error · `"unknown"` or network failure → "Something went wrong — please try again." In all error cases, restore the Send button to its enabled state so the user can retry without refreshing.
