# prd.md — Product Requirements Document
## Music AI Chatbot

---

## Vision

Music AI is a topic-specialized conversational assistant focused exclusively on music. It gives users a friendly, knowledgeable companion for discovering songs, understanding theory, getting production advice, decoding lyrics, building playlists, and tracking trends. The experience must feel like messaging a music-obsessed friend — warm, direct, and genuinely useful — not a cautious corporate FAQ bot.

---

## Target User

- Music fans seeking personalized discovery and recommendations
- Beginner musicians learning theory, chords, scales, or how to practice
- Aspiring producers exploring DAWs, gear, and workflow
- Curious listeners who want to understand what they are hearing
- Students using music as a subject of study or creative exploration

---

## Must-Have Features

### 1. Topic-Specialized Chat
- The bot answers questions about: songs, artists, genres, music theory (chords, scales, rhythm, harmony, melody), lyrics and meaning, music production, learning instruments, playlist building, and current trends.
- Responses must be concise and conversational — short paragraphs, not walls of text.
- **The bot must be helpful by default.** Routine music questions (e.g. "what key is Happy Birthday in?", "how do I improve my strumming?", "what DAW should a beginner use?") must receive real, substantive answers.
- Disclaimers are appropriate where genuinely relevant (e.g. "ear training results vary by practice frequency") but must accompany the answer, not replace it.
- **Refuse only:** questions completely unrelated to music, requests for harmful content, and anything clearly outside the music domain. Never refuse routine music questions.

### 2. Image Upload with Topic Verification
- Users can attach an image alongside any text message.
- The backend sends the image and text together to Gemini's multimodal endpoint (`/vision`).
- **Music-related images** (instruments, sheet music, album covers, DAW screenshots, chord charts, concert photos, studio gear, tablature) must be analyzed and discussed helpfully.
- **Non-music images** (food, selfies, landscapes, unrelated documents) must be redirected politely: "This image doesn't seem music-related — feel free to share something like sheet music, an instrument, or an album cover and I can help!"

### 3. Empty Message Guard
- The Send button must be **disabled** when the textarea is empty or contains only whitespace.
- The button activates the moment the user types at least one non-whitespace character.
- Enforced at the frontend — zero empty requests must reach the backend.

### 4. Markdown Rendering
- Gemini natively returns Markdown (`**bold**`, `*italics*`, bullet lists, numbered lists).
- All Markdown must render as formatted HTML inside chat bubbles.
- Raw `**` and `*` symbols must never be visible to the user.
- Implemented via `marked.js` loaded from CDN.

### 5. Multi-Turn Conversation History
- The frontend maintains a `conversationHistory` array and sends it with every `/chat` request.
- Follow-up questions must work correctly (e.g. "tell me more about that artist" after a previous answer).

### 6. Structured Error Handling

| Error type | Backend response | Frontend display |
|---|---|---|
| HTTP 429 — rate limit | Retry once after 2s; if still failing → `{"error": "rate_limit"}` | "Music AI is a bit busy right now — try again in a moment." |
| HTTP 403 / PermissionDenied / GoogleAPIError | `{"error": "auth", "detail": "<actual exception message>"}` | Show `detail` verbatim in chat bubble |
| All other exceptions | Log traceback; `{"error": "unknown"}` | "Something went wrong — please try again." |

The auth error **must** show the real exception message — never a generic string. This is critical for students debugging invalid or misconfigured API keys.

---

## Non-Goals

- No user accounts, login, or cross-session chat history persistence
- No music playback, streaming, or Spotify/Apple Music/YouTube integration
- No image generation or audio generation
- No real-time external data feeds (e.g. live chart rankings)
- No support for non-music topics — intentionally scoped
- No mobile app — web browser only

---

## Success Criteria

| Criterion | Target |
|---|---|
| Routine music questions answered with real content | 95%+ of in-scope questions get a substantive answer |
| Empty send blocked | 100% — zero empty messages reach the backend |
| Markdown renders correctly in all bubbles | Bold, italics, and lists render as HTML; no raw symbols visible |
| Music images analyzed; non-music images redirected | Both cases handled correctly |
| 429 handled gracefully | One retry fires; user sees friendly message on second failure |
| 403 / auth errors surface verbatim detail | Actual API exception shown in chat; never swallowed |
| Text-only response latency | Under 5 seconds on free tier (15 RPM limit) |
