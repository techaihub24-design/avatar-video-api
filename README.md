# Cinematic Image to Video API (FREE)

This API converts a single image + audio into a short cinematic vertical video.
- CPU-based (FREE hosting friendly)
- Perfect for Shorts, Reels, documentaries
- Built with FastAPI + FFmpeg

## Run locally
```bash
pip install -r requirements.txt
uvicorn app:app --reload
```
Open http://127.0.0.1:8000/docs

## Endpoint
POST /image-to-video
multipart/form-data:
- image: file
- audio: file
