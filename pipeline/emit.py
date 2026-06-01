# pipeline/emit.py

import json
import uuid
import os


class EventEmitter:

    def __init__(self, output_file):

        self.output_file = output_file

        output_dir = os.path.dirname(output_file)

        if output_dir:
            os.makedirs(
                output_dir,
                exist_ok=True
            )

    def emit(self, event):

        event["event_id"] = str(
            uuid.uuid4()
        )

        with open(
            self.output_file,
            "a",
            encoding="utf-8"
        ) as f:

            f.write(
                json.dumps(event)
            )

            f.write("\n")