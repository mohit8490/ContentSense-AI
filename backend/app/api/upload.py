from fastapi import APIRouter, UploadFile, File
from datetime import datetime
import os

from app.database.mongodb import db

from app.services.scene_detector import (
    detect_scenes
)

from app.services.frame_extractor import (
    extract_frames
)

from app.services.nsfw_detector import (
    detect_nsfw
)

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)

UPLOAD_DIR = "app/uploads"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


@router.post("/video")
async def upload_video(
    video: UploadFile = File(...)
):

    # Save Uploaded Video
    file_path = os.path.join(
        UPLOAD_DIR,
        video.filename
    )

    with open(file_path, "wb") as buffer:

        buffer.write(
            await video.read()
        )

    # Scene Detection
    scenes = detect_scenes(
        file_path
    )

    # Frame Extraction
    frames = extract_frames(
        file_path
    )

    # NSFW Detection
    nsfw_results = detect_nsfw(
        frames
    )

    # Save Metadata To MongoDB
    result = await db.videos.insert_one(
        {
            "filename": video.filename,
            "filepath": file_path,
            "status": "uploaded",

            "total_scenes": len(
                scenes
            ),

            "total_frames": len(
                frames
            ),

            "scenes": scenes,

            "nsfw_results": nsfw_results,

            "created_at": datetime.utcnow()
        }
    )

    return {
        "message": "Video Uploaded",

        "video_id": str(
            result.inserted_id
        ),

        "filename": video.filename,

        "total_scenes": len(
            scenes
        ),

        "total_frames": len(
            frames
        ),

        # only first 5 shown in response
        "nsfw_results": nsfw_results[:5],

        "scenes": scenes
    }