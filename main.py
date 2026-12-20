
import edge_tts
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import Response

app = FastAPI(title="KaanX TTS")

VOICE = "tr-TR-EmelNeural"
RATE = "+5%"
PITCH = "+3Hz"

@app.get("/")
def home():
    return {
        "status": "online",
        "voice": VOICE,
        "rate": RATE,
        "pitch": PITCH
    }

@app.get("/tts")
async def tts(text: str = Query(..., min_length=1, max_length=1200)):
    try:
        communicate = edge_tts.Communicate(
            text=text,
            voice=VOICE,
            rate=RATE,
            pitch=PITCH
        )

        audio = bytearray()

        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio.extend(chunk["data"])

        if not audio:
            raise HTTPException(502, "Ses olusturulamadi")

        return Response(
            content=bytes(audio),
            media_type="audio/mpeg"
        )

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(502, "TTS ses hatasi")
