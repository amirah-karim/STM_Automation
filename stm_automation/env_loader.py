import json
import os

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

ENVIRONMENT = os.environ.get(
    "STM_ENV",
    "sapura"
)

CONFIG_FILE = os.path.join(
    BASE_DIR,
    "config",
    f"{ENVIRONMENT}.json"
)

with open(CONFIG_FILE) as f:
    ENV = json.load(f)
