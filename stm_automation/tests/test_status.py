import csv
import os
import pandas as pd
import sys
import time

sys.path.append("/mnt/d/libstm-sdk-0.1.0/examples")

from common import session
from datetime import datetime

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.append(BASE_DIR)

from report_helper import write_report

ENV_NAME = os.environ.get(
    "STM_ENV",
    "sapura"
)

csv_file = os.path.join(
    BASE_DIR,
    "data",
    ENV_NAME,
    "status.csv"
)

report_file = os.path.join(
    BASE_DIR,
    "reports",
    "results_status.csv"
)

from env_loader import ENV

df = pd.read_csv(csv_file)

with open(report_file, "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "timestamp",
        "case_id",
        "status"
    ])

    passed = 0
    failed = 0

    with session() as s:

        for _, row in df.iterrows():

            start_time = time.time()

            try:

                target = ENV["targets"]["status"]

                result = s.status(
                    target,
                    int(row["code"])
                )

                status = (
                    "PASS"
                    if result["status"] == "accepted"
                    else "FAIL"
                )

            except Exception as e:

                status = "FAIL"

                print(
                    f"{row['case_id']} ERROR: {e}"
                )
            duration = round(
                time.time() - start_time,
                2
            )

            if status == "PASS":
                passed += 1
            else:
                failed += 1

            write_report(
                "STATUS",
                row["case_id"],
                status,
                duration,
                result
            )

            print(
                f"{row['case_id']} {status}"
            )

total = passed + failed

print("\n================================")
print("STATUS TEST SUMMARY")
print("================================")
print(f"Total : {total}")
print(f"PASS  : {passed}")
print(f"FAIL  : {failed}")
print("================================")
