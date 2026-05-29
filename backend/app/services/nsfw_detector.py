import opennsfw2
import os


def detect_nsfw(frame_paths):

    results = []

    for frame_path in frame_paths:

        score = opennsfw2.predict_image(
            frame_path
        )

        results.append(
            {
                "frame": os.path.basename(frame_path),
                "score": float(score)
            }
        )

    return results