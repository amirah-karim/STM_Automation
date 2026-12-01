import json
import os
import sys

sys.path.append("/mnt/d/libstm-sdk-0.1.0/examples")

from common import config
from stm import Stm

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

cfg = config()

with open(
    os.path.join(
        BASE_DIR,
        "config",
        "caller.json"
    )
) as f:
    caller_cfg = json.load(f)

with open(
    os.path.join(
        BASE_DIR,
        "config",
        "receiver.json"
    )
) as f:
    receiver_cfg = json.load(f)

caller = None
receiver = None

try:

    print("Logging in caller...")

    caller = Stm(
        cfg["lib"],
        {},
        None
    )

    caller.login(
        host=cfg["host"],
        port=cfg["port"],
        user=caller_cfg["username"],
        secret=caller_cfg["password"],
        timeout_ms=15000
    )

    print(
        f"Caller Login Success : {caller_cfg['username']}"
    )

    print("Logging in receiver...")

    receiver = Stm(
        cfg["lib"],
        {},
        None
    )

    receiver.login(
        host=cfg["host"],
        port=cfg["port"],
        user=receiver_cfg["username"],
        secret=receiver_cfg["password"],
        timeout_ms=15000
    )

    print(
        f"Receiver Login Success : {receiver_cfg['username']}"
    )

    print("\n✅ BOTH ACCOUNTS LOGGED IN SUCCESSFULLY")

except Exception as e:

    print(f"\n❌ ERROR : {e}")

finally:

    if caller:
        try:
            caller.logout()
            caller.close()
        except:
            pass

    if receiver:
        try:
            receiver.logout()
            receiver.close()
        except:
            pass
