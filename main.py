
import os
import httpx
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import Response

app = FastAPI(title="KaanX Murat TTS")

FISH_API_KEY = os.getenv("FISH_API_KEY")
MURAT_VOICE_ID = "c006808fee7148e5b7f8586f0a341ddf"

@app.get("/")
def home():
    return {
        "status": "KaanX TTS online",
        "voice": "Murat",
        "model": "s3-pro"
    }

@app.get("/tts")
async def tts(text: str = Query(..., min_length=1, max_length=1200)):
    if not FISH_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="FISH_API_KEY ayarlanmamis"
        )

    headers = {
        "Authorization": f"Bearer {FISH_API_KEY}",
        "Content-Type": "application/json",
        "model": "s3-pro"
    }

    payload = {
        "text": text,
        "reference_id": MURAT_VOICE_ID
    }

    try:
        async with httpx.AsyncClient(timeout=60) as client:
            result = await client.post(
                "https://api.fish.audio/v1/tts",
                headers=headers,
                json=payload
            )

        if result.status_code != 200:
            raise HTTPException(
                status_code=502,
                detail="Fish Audio ses hatasi: " + result.text[:300]
            )

        if not result.content:
            raise HTTPException(
                status_code=502,
                detail="Bos ses dosyasi"
            )

        return Response(
            content=result.content,
            media_type="audio/mpeg",
            headers={
                "Content-Disposition": "inline; filename=kaanx.mp3"
            }
        )

    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=502, detail=str(exc))
