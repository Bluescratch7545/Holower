import json
import os

FILE = "channel.dat"

def load_channel():

    if not os.path.exists(FILE):
        return {}

    try:
        with open(FILE, "r") as f:
            return json.load(f)

    except:
        return {}


def save_channel(data):

    with open(FILE, "w") as f:
        json.dump(data, f)