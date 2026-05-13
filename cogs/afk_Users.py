afkUsers = {}
emptyListPrefab = {}

import json
import os

FILE = "list.dat"

def load_afk():

    if not os.path.exists(FILE):
        return {}

    try:
        with open(FILE, "r") as f:
            return json.load(f)

    except:
        return {}


def save_afk(data):

    with open(FILE, "w") as f:
        json.dump(data, f)