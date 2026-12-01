import csv
import os
import pandas as pd
import sys
import time

from datetime import datetime

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.append(BASE_DIR)

sys.path.append(
    "/mnt/d/libstm-sdk-0.1.0/examples"
)

from common import session
from report_helper import write_report

ENV_NAME = os.environ.get(
    "STM_ENV",
    "sapura"
)

csv_file = os.path.join(
    BASE_DIR,
    "data",
    ENV_NAME,
    "group_call.csv"
)

report_file = os.path.join(
    BASE_DIR,
    "reports",
    "results_group_call.csv"
)

from env_loader import ENV

df = pd.read_csv(csv_file)

passed = 0
failed = 0

with open(report_file, "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "timestamp",
        "case_id",
        "status",
        "response"
    ])

    with session() as s:

        for _, row in df.iterrows():

            result = None
            ptt_event = None
            start_time = time.time()

            try:

                call = s.call_start(
                    "group",
                    ENV["targets"]["group_call"],
                    monitor=True,
                    wait="connected",
                    timeout_ms=20000
                )

                call_id = call["call_id"]

                print(
                    f"Call Connected : {call_id}"
                )

                if row["test_type"] in [
                    "CALL_PTT",
                    "CALL_PTT_TONE",
                    "CALL_PTT_WAV"
                ]:

                    print("PTT ON")

                    s.ptt(
                        call_id,
                        True
                    )

                    ptt_event = s.wait_event(
                        "call.ptt",
                        15
                    )

                    print(
                        f"PTT Event Raw: {ptt_event}"
                    )

                    if not ptt_event:
                        raise Exception(
                            "PTT grant event not received"
                        )

                    state = ptt_event["data"]["state"]

                    if state != "granted":
                        raise Exception(
                            f"Unexpected PTT state : {state}"
                        )

                    print(
                        f"PTT Event : {ptt_event}"
                    )

                    if row["test_type"] == "CALL_PTT_TONE":

                        print(
                            "Sending Tone..."
                        )

                        tone_result = s.audio(
                            call_id,
                            "tone",
                            hz=1000,
                            level_pct=25,
                            duration_ms=5000
                        )

                        print(
                            f"Tone Result : {tone_result}"
                        )
                    if row["test_type"] == "CALL_PTT_WAV":

                        wav_file = os.path.join(
                            BASE_DIR,
                            "wav",
                            row["wav_file"]
                        )

                        print(
                            f"Playing WAV : {wav_file}"
                        )

                        audio_result = s.audio(
                            call_id,
                            "file",
                            path=wav_file
                        )

                        print(
                            f"Audio Result : {audio_result}"
                        )

                    time.sleep(2)

                    print("PTT OFF")

                    s.ptt(
                        call_id,
                        False
                    )

                    s.wait_event(
                        "call.ptt",
                        3
                    )

                time.sleep(
                    int(row["hold_time"])
                )

                call_end_result = s.call_end(call_id)

                result = {
                    "test_type": row["test_type"],
                    "call_end": call_end_result
                }

                if ptt_event:
                    result["ptt_event"] = ptt_event

                status = "PASS"

            except Exception as e:

                status = "FAIL"
                result = str(e)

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

            writer.writerow([
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                row["case_id"],
                status,
                str(result)
            ])

            write_report(
                "GROUP_CALL",
                row["case_id"],
                status,
                duration,
                result
            )

            print(
                f"{row['case_id']} {status}"
            )

            print(
               "Waiting 5 seconds before next scenario..."
            )

            time.sleep(5)

total = passed + failed

print("\n================================")
print("GROUP CALL TEST SUMMARY")
print("================================")
print(f"Total : {total}")
print(f"PASS  : {passed}")
print(f"FAIL  : {failed}")
print("================================")
