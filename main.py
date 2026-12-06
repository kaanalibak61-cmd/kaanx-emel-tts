from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import Response
import edge_tts

app = FastAPI(title="KaanX EmelNeural TTS")

@app.get("/")
def home():
    return {"status": "KaanX TTS online", "voice": "tr-TR-EmelNeural"}

@app.get("/tts")
async def tts(text: str = Query(..., min_length=1, max_length=1200)):
    try:
        communicator = edge_tts.Communicate(
            text=text,
            voice="tr-TR-EmelNeural",
            rate="+0%",
            pitch="+0Hz"
        )
        audio = bytearray()
        async for chunk in communicator.stream():
            if chunk["type"] == "audio":
                audio.extend(chunk["data"])
        if not audio:
            raise HTTPException(status_code=502, detail="Ses üretilemedi")
        return Response(content=bytes(audio), media_type="audio/mpeg")
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=502, detail=str(exc))
