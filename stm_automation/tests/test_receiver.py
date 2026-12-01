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

ENV_NAME = os.environ.get(
    "STM_ENV",
    "sapura"
)

os.environ["STM_ENV_FILE"] = os.path.join(
    BASE_DIR,
    "config",
    ENV_NAME,
    "receiver.env"
)

from common import session

print("Receiver Ready...")

with session() as s:

    print(s.login_info)

    incoming = s.wait_event(
        "call.incoming",
        120
    )

    if not incoming:
        raise Exception(
            "No incoming call received"
        )

    print(
        f"Incoming Call : {incoming}"
    )

    call_id = incoming["data"]["call_id"]

    answer = s.call_answer(
        call_id
    )

    print(
        f"Answered : {answer}"
    )

    released = s.wait_event(
        "call.released",
        120
    )

    print(
        f"Released : {released}"
    )

print("Receiver Completed")
