from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from video_utils import create_cinematic_video
import os
import shutil

app = FastAPI(
    title="Cinematic Image to Video API",
    description="Convert image + audio into short cinematic video (FREE CPU-based)",
    version="1.0"
)

TEMP_DIR = "temp"
os.makedirs(TEMP_DIR, exist_ok=True)

@app.post("/image-to-video")
async def image_to_video(
    image: UploadFile = File(...),
    audio: UploadFile = File(...)
):
    image_path = f"{TEMP_DIR}/image.jpg"
    audio_path = f"{TEMP_DIR}/audio.mp3"

    with open(image_path, "wb") as f:
        shutil.copyfileobj(image.file, f)

    with open(audio_path, "wb") as f:
        shutil.copyfileobj(audio.file, f)

    video_name = create_cinematic_video(image_path, audio_path)
    video_path = f"{TEMP_DIR}/{video_name}"

    return FileResponse(
        video_path,
        media_type="video/mp4",
        filename="cinematic_video.mp4"
    )
