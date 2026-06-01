import json

class StoreLayout:

    def __init__(self, path):

        with open(path) as f:
            self.data = json.load(f)

    def get_zones(self, store_id):
        return self.data[store_id]["zones"]