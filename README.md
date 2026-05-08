# Music AI Chatbot

A topic-specialized conversational assistant focused exclusively on music, powered by Gemini 2.5 Flash-Lite and FastAPI.

## Features
- **Music Specialist**: Expert knowledge in songs, artists, theory, and production.
- **Multimodal (Vision)**: Analyze music-related images like sheet music, instruments, and album art.
- **Markdown Support**: Beautifully rendered responses with bold text, italics, and lists.
- **Responsive UI**: Modern, music-themed chat interface.

## Tech Stack
- **Backend**: FastAPI (Python)
- **AI**: Google Gemini API (`gemini-2.5-flash-lite`)
- **Frontend**: HTML5, Tailwind CSS, Vanilla JS, Marked.js

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Create a `.env` file with your `GEMINI_API_KEY`.
3. Run the application:
   ```bash
   python main.py
   ```
4. Open `http://localhost:8000` in your browser.
