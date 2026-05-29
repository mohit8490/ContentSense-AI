from scenedetect import open_video
from scenedetect import SceneManager
from scenedetect.detectors import ContentDetector


def detect_scenes(video_path: str):

    video = open_video(video_path)

    scene_manager = SceneManager()

    scene_manager.add_detector(
        ContentDetector()
    )

    scene_manager.detect_scenes(
        video
    )

    scene_list = scene_manager.get_scene_list()

    scenes = []

    for i, scene in enumerate(scene_list):

        scenes.append(
            {
                "scene_number": i + 1,
                "start": str(scene[0]),
                "end": str(scene[1])
            }
        )

    return scenes