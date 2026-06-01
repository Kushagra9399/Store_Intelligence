# pipeline/detect.py

import cv2
import uuid

from datetime import datetime

from ultralytics import YOLO

from pipeline.emit import EventEmitter
from pipeline.tracker import VisitorTracker


class StoreDetector:

    def __init__(
        self,
        store_id,
        camera_id,
        output_file
    ):

        self.store_id = store_id

        self.camera_id = camera_id

        self.output_file = output_file

        self.model = YOLO("yolov8n.pt")

        self.tracker = VisitorTracker()

        self.emitter = EventEmitter(
            output_file
        )

        self.fps = 15

    def get_zone(self, cx, cy):

        """
        Temporary zones.

        Replace later from store layout.
        """

        if cx < 400:
            return "SKINCARE"

        elif cx < 850:
            return "FOH"

        else:
            return "MAKEUP"

    def create_event(
        self,
        visitor_id,
        event_type,
        zone_id=None,
        dwell_ms=0
    ):

        return {
            "event_id": str(uuid.uuid4()),
            "store_id": self.store_id,
            "camera_id": self.camera_id,
            "visitor_id": visitor_id,
            "event_type": event_type,
            "timestamp": datetime.utcnow().isoformat(),
            "zone_id": zone_id,
            "dwell_ms": dwell_ms,
            "is_staff": False,
            "confidence": 0.90,
            "metadata": {}
        }

    def process_video(self, video_path):

        cap = cv2.VideoCapture(video_path)

        frame_id = 0

        while True:

            success, frame = cap.read()

            if not success:
                break

            frame_id += 1

            self.process_frame(
                frame,
                frame_id
            )

        cap.release()

    def process_frame(
        self,
        frame,
        frame_id
    ):

        results = self.model(
            frame,
            verbose=False
        )

        detections = []

        for box in results[0].boxes:

            cls = int(box.cls[0])

            if cls != 0:
                continue

            conf = float(box.conf[0])

            if conf < 0.30:
                continue

            x1, y1, x2, y2 = (
                box.xyxy[0].tolist()
            )

            detections.append(
                [
                    x1,
                    y1,
                    x2,
                    y2,
                    conf
                ]
            )

        tracks = self.tracker.update(
            detections
        )

        for visitor_id, track in tracks.items():

            x1, y1, x2, y2 = track["bbox"]

            cx = int((x1 + x2) / 2)
            cy = int((y1 + y2) / 2)

            current_zone = self.get_zone(
                cx,
                cy
            )

            previous_zone = track[
                "current_zone"
            ]

            if previous_zone is None:

                track["current_zone"] = (
                    current_zone
                )

                track[
                    "zone_start_frame"
                ] = frame_id

                event = self.create_event(
                    visitor_id,
                    "ZONE_ENTER",
                    current_zone
                )

                self.emitter.emit(
                    event
                )

                continue

            if current_zone != previous_zone:

                exit_event = self.create_event(
                    visitor_id,
                    "ZONE_EXIT",
                    previous_zone
                )

                self.emitter.emit(
                    exit_event
                )

                enter_event = self.create_event(
                    visitor_id,
                    "ZONE_ENTER",
                    current_zone
                )

                self.emitter.emit(
                    enter_event
                )

                track["current_zone"] = (
                    current_zone
                )

                track[
                    "zone_start_frame"
                ] = frame_id

            dwell_frames = (
                frame_id
                - track[
                    "zone_start_frame"
                ]
            )

            dwell_seconds = (
                dwell_frames
                / self.fps
            )

            if (
                dwell_seconds > 30
                and dwell_frames
                % (30 * self.fps)
                == 0
            ):

                dwell_event = self.create_event(
                    visitor_id,
                    "ZONE_DWELL",
                    current_zone,
                    int(
                        dwell_seconds
                        * 1000
                    )
                )

                self.emitter.emit(
                    dwell_event
                )