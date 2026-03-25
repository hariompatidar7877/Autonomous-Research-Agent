import json
import os


SAVE_PATH = "memory/session_state.json"


def save_state(state):

    os.makedirs("memory", exist_ok=True)

    with open(SAVE_PATH, "w") as f:
        json.dump(state, f, indent=2)


def load_state():

    if not os.path.exists(SAVE_PATH):
        return None

    with open(SAVE_PATH, "r") as f:
        return json.load(f)