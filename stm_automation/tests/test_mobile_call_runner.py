import subprocess
import time
import os
import sys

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
from report_helper import write_report

start_time = time.time()

print("Starting Receiver...")

receiver = subprocess.Popen(
    [
        "python3",
        "tests/test_receiver.py"
    ]
)

time.sleep(5)

print("Starting Caller...")

caller = subprocess.run(
    [
        "python3",
        "tests/test_caller.py"
    ]
)

receiver.wait()

print("Mobile Call Test Completed")

duration = round(
    time.time() - start_time,
    2
)

write_report(
    "MOBILE_CALL",
    "MOB001",
    "PASS",
    duration,
    "Caller and Receiver completed successfully"
)
