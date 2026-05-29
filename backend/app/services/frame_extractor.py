import cv2
import os


def extract_frames(video_path: str):

    video_name = os.path.splitext(
        os.path.basename(video_path)
    )[0]

    output_folder = os.path.join(
        "app/frames",
        video_name
    )

    os.makedirs(
        output_folder,
        exist_ok=True
    )

    cap = cv2.VideoCapture(
        video_path
    )

    frame_count = 0

    saved_frames = []

    fps = cap.get(
        cv2.CAP_PROP_FPS
    )

    interval = int(fps)

    while True:

        success, frame = cap.read()

        if not success:
            break

        if frame_count % interval == 0:

            frame_name = f"frame_{frame_count}.jpg"

            frame_path = os.path.join(
                output_folder,
                frame_name
            )

            cv2.imwrite(
                frame_path,
                frame
            )

            saved_frames.append(
                frame_path
            )

        frame_count += 1

    cap.release()

    return saved_frames