import os

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

def get_data_file(filename):
    return os.path.join(
        BASE_DIR,
        "data",
        filename
    )

def get_report_file(filename):
    return os.path.join(
        BASE_DIR,
        "reports",
        filename
    )

