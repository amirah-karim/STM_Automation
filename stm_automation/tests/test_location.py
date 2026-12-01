import csv
import os
import pandas as pd
import sys
import time

sys.path.append("/mnt/d/libstm-sdk-0.1.0/examples")

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.append(BASE_DIR)

from common import session
from datetime import datetime
from report_helper import write_report

ENV_NAME = os.environ.get(
    "STM_ENV",
    "sapura"
)

csv_file = os.path.join(
    BASE_DIR,
    "data",
    ENV_NAME,
    "location.csv"
)

report_file = os.path.join(
    BASE_DIR,
    "reports",
    "results_location.csv"
)

df = pd.read_csv(csv_file)

with open(report_file, "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "timestamp",
        "case_id",
        "status",
        "response"
    ])

    passed = 0
    failed = 0

    with session() as s:

        for _, row in df.iterrows():

            result = None
            start_time = time.time()

            try:

                extra = {}

                if pd.notna(row["called"]):
                    extra["called"] = int(row["called"])

                if pd.notna(row["party"]):
                    extra["party"] = str(row["party"])

                if pd.notna(row["accuracy_m"]):
                    extra["accuracy_m"] = int(row["accuracy_m"])

                if pd.notna(row["altitude_m"]):
                    extra["altitude_m"] = int(row["altitude_m"])

                if pd.notna(row["speed_kmh"]):
                    extra["speed_kmh"] = float(row["speed_kmh"])

                if pd.notna(row["heading_deg"]):
                    extra["heading_deg"] = float(row["heading_deg"])

                result = s.location(
                    float(row["latitude"]),
                    float(row["longitude"]),
                    **extra
                )

                status = "PASS"

            except Exception as e:

                status = "FAIL"
                result = str(e)

            duration = round(
                time.time() - start_time,
                2
            )


            if status == "PASS":
                passed += 1
            else:
                failed += 1

                print(
                    f"{row['case_id']} ERROR: {e}"
                )

            write_report(
                "LOCATION",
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
print("LOCATION TEST SUMMARY")
print("================================")
print(f"Total : {total}")
print(f"PASS  : {passed}")
print(f"FAIL  : {failed}")
print("================================")
