import os
import sys
import time

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.append(BASE_DIR)

sys.path.append(
    "/mnt/d/libstm-sdk-0.1.0/examples"
)

from env_loader import ENV

ENV_NAME = os.environ.get(
    "STM_ENV",
    "sapura"
)

os.environ["STM_ENV_FILE"] = os.path.join(
    BASE_DIR,
    "config",
    ENV_NAME,
    "caller.env"
)

from common import session

RECEIVER_ISSI = ENV["targets"]["mobile_call"]

print(
    f"Mobile Call Target: {RECEIVER_ISSI}"
)

print("Caller Started...")

with session() as s:

    call = s.call_start(
        "mobile",
        RECEIVER_ISSI,
        wait="connected",
        timeout_ms=30000
    )

    print(
        f"Connected : {call}"
    )

    time.sleep(10)

    end_result = s.call_end(
        call["call_id"]
    )

    print(
        f"Ended : {end_result}"
    )

print("Caller Completed")
