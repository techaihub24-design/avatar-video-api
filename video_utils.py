import subprocess
import uuid

def create_cinematic_video(image_path, audio_path):
    output_name = f"{uuid.uuid4()}.mp4"
    output_path = f"temp/{output_name}"

    command = [
        "ffmpeg",
        "-y",
        "-loop", "1",
        "-i", image_path,
        "-i", audio_path,
        "-t", "8",
        "-vf",
        "zoompan=z='min(zoom+0.0006,1.12)':d=125,scale=720:1280",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-shortest",
        output_path
    ]

    subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return output_name
