# test_detector.py

from pipeline.detect import (
    StoreDetector
)

detector = StoreDetector(
    store_id="ST1008",
    camera_id="CAM2",
    output_file="events/events.jsonl"
)

detector.process_video(
    "videos/CAM 1.mp4"
)