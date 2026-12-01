import csv
import os

from datetime import datetime

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

REPORT_DIR = os.path.join(
    BASE_DIR,
    "reports"
)

ENV_NAME = os.environ.get(
    "STM_ENV",
    "sapura"
)

MASTER_REPORT = os.path.join(
    REPORT_DIR,
    f"{ENV_NAME}_master_report.csv"
)


def initialise_report():

    os.makedirs(
        REPORT_DIR,
        exist_ok=True
    )

    with open(
        MASTER_REPORT,
        "w",
        newline=""
    ) as f:

        writer = csv.writer(f)

        writer.writerow([
            "timestamp",
            "test_type",
            "case_id",
            "status",
            "duration_s",
            "response"
        ])


def write_report(
    test_type,
    case_id,
    status,
    duration,
    response
):

    os.makedirs(
        REPORT_DIR,
        exist_ok=True
    )

    with open(
        MASTER_REPORT,
        "a",
        newline=""
    ) as f:

        writer = csv.writer(f)

        writer.writerow([
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            test_type,
            case_id,
            status,
            duration,
            str(response)
        ])
