# pipeline/tracker.py

import uuid
import math


class VisitorTracker:

    def __init__(self):

        self.tracks = {}

        self.max_distance = 120

    def _center(self, box):

        x1, y1, x2, y2 = box

        return (
            (x1 + x2) / 2,
            (y1 + y2) / 2
        )

    def update(self, detections):

        updated_tracks = {}

        assigned = set()

        for track_id, track in self.tracks.items():

            best_match = None
            best_distance = 999999

            old_center = track["center"]

            for i, det in enumerate(detections):

                if i in assigned:
                    continue

                new_center = self._center(det[:4])

                distance = math.dist(
                    old_center,
                    new_center
                )

                if distance < best_distance:

                    best_distance = distance

                    best_match = i

            if (
                best_match is not None
                and best_distance < self.max_distance
            ):

                det = detections[best_match]

                assigned.add(best_match)

                updated_tracks[track_id] = {
                    "center": self._center(det[:4]),
                    "bbox": det[:4],
                    "frames": track["frames"] + 1,
                    "current_zone": track["current_zone"],
                    "zone_start_frame": track["zone_start_frame"]
                }

        for i, det in enumerate(detections):

            if i in assigned:
                continue

            track_id = f"VIS_{uuid.uuid4().hex[:8]}"

            updated_tracks[track_id] = {
                "center": self._center(det[:4]),
                "bbox": det[:4],
                "frames": 1,
                "current_zone": None,
                "zone_start_frame": 0
            }

        self.tracks = updated_tracks

        return self.tracks