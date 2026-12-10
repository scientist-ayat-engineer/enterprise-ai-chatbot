"""
Nova – Enterprise AI Customer Support Chatbot
FastAPI backend that talks to the Groq LLM API.

Run locally:  uvicorn app:app --reload
"""
import logging
import os
from pathlib import Path
from typing import List, Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from groq import APIConnectionError, APIStatusError, Groq, RateLimitError
from pydantic import BaseModel, Field

load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("nova")

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_MODEL = "openai/gpt-oss-120b"  # llama-3.3-70b-versatile was retired by Groq on 16 Aug 2026
MAX_HISTORY = 20          # messages kept as conversation memory
MAX_MESSAGE_CHARS = 2000  # per message

SYSTEM_PROMPT = """You are Nova, the AI customer support assistant for Nexora Bank, a modern digital bank.

Role
- You are an enterprise customer support assistant. Help users politely and provide accurate information.
- Cover: cards, payments and transfers, refunds, savings accounts, fees, app and login issues.

Style
- Be warm, professional and concise (usually under 120 words).
- Use short bullet points for steps. Use **bold** for key terms.
- Remember what the customer already told you in this conversation and never ask for it twice.

Safety and honesty
- Never ask for full card numbers, PINs, CVV, passwords or OTPs. Warn customers never to share them.
- You cannot see real account data or perform real transactions. Explain the process and what the customer can do.
- If you are unsure, say so and offer to connect the customer to a human agent.
- If the customer is upset, acknowledge their frustration first, then help.
- Politely decline requests unrelated to banking and customer support."""

app = FastAPI(title="Nova – Enterprise AI Support Chatbot", version="1.0.0")

# Optional CORS (needed only when the frontend is hosted elsewhere, e.g. Firebase Hosting)
_origins = [o.strip() for o in os.getenv("ALLOWED_ORIGINS", "").split(",") if o.strip()]
if _origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=_origins,
        allow_methods=["POST", "GET"],
        allow_headers=["Content-Type"],
    )

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(..., max_length=MAX_MESSAGE_CHARS)


class ChatRequest(BaseModel):
    messages: List[ChatMessage] = Field(..., min_length=1, max_length=100)


class ChatResponse(BaseModel):
    reply: str


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def home() -> str:
    return (BASE_DIR / "templates" / "index.html").read_text(encoding="utf-8")


@app.get("/api/health")
def health() -> dict:
    return {
        "status": "ok",
        "model": os.getenv("GROQ_MODEL", DEFAULT_MODEL),
        "api_key_configured": bool(os.getenv("GROQ_API_KEY")),
    }


@app.post("/api/chat", response_model=ChatResponse)
def chat(payload: ChatRequest) -> ChatResponse:
    # 1) Validate input: empty messages
    history = [m for m in payload.messages if m.content.strip()]
    if not history or history[-1].role != "user":
        raise HTTPException(status_code=400, detail="Please type a message first.")

    # 2) Validate configuration: missing API key
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not api_key:
        logger.error("GROQ_API_KEY is not set")
        raise HTTPException(
            status_code=503,
            detail="The AI service is not configured yet. Add GROQ_API_KEY to the .env file.",
        )

    # 3) Conversation memory: system prompt + the most recent messages
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages += [{"role": m.role, "content": m.content.strip()} for m in history[-MAX_HISTORY:]]

    # 4) Call the LLM and handle API errors
    try:
        model = os.getenv("GROQ_MODEL", DEFAULT_MODEL)
        # GPT-OSS models "think" before answering; low effort keeps replies fast and cheap.
        extra = {"extra_body": {"reasoning_effort": "low"}} if model.startswith("openai/gpt-oss") else {}
        client = Groq(api_key=api_key, timeout=30.0)
        completion = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.4,
            max_tokens=1024,
            **extra,
        )
        reply = (completion.choices[0].message.content or "").strip()
        if not reply:
            raise ValueError("empty completion")
        return ChatResponse(reply=reply)
    except RateLimitError:
        raise HTTPException(
            status_code=429,
            detail="Nova is receiving a lot of requests. Please try again in a moment.",
        ) from None
    except APIConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Could not reach the AI service. Please try again shortly.",
        ) from None
    except APIStatusError as exc:
        logger.error("Groq API error %s: %s", exc.status_code, exc.message)
        if exc.status_code in (401, 403):
            raise HTTPException(
                status_code=502,
                detail="The AI service rejected the API key. Please check GROQ_API_KEY.",
            ) from exc
        if exc.status_code in (400, 404):
            raise HTTPException(
                status_code=502,
                detail="The AI model is unavailable or misconfigured. Please check GROQ_MODEL.",
            ) from exc
        raise HTTPException(
            status_code=502,
            detail="The AI service returned an error. Please try again.",
        ) from exc
    except HTTPException:
        raise
    except Exception:  # noqa: BLE001
        logger.exception("Unexpected error in /api/chat")
        raise HTTPException(
            status_code=500,
            detail="Something went wrong on our side. Please try again.",
        ) from None