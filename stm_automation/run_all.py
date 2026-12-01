from report_helper import initialise_report
import os
import subprocess

initialise_report()

STM_ENV = os.environ.get(
    "STM_ENV",
    "sapura"
)

TEST_MODULE = os.environ.get(
    "TEST_MODULE",
    "ALL"
)

print("================================")
print("STM AUTOMATION TEST SUITE")
print("================================")
print(f"Environment : {STM_ENV}")
print(f"Module      : {TEST_MODULE}")
print("================================")

if TEST_MODULE in ["ALL", "SDS"]:

    print("Running SDS Tests...")
    subprocess.run(
        ["python3", "tests/test_sds.py"]
    )

if TEST_MODULE in ["ALL", "STATUS"]:

    print("\nRunning Status Tests...")
    subprocess.run(
        ["python3", "tests/test_status.py"]
    )

if TEST_MODULE in ["ALL", "LOCATION"]:

    print("\nRunning Location Tests...")
    subprocess.run(
        ["python3", "tests/test_location.py"]
    )

if TEST_MODULE in ["ALL", "GROUP_CALL"]:

    print("\nRunning Group Call Tests...")
    subprocess.run(
        ["python3", "tests/test_group_call.py"]
    )

if TEST_MODULE in ["ALL", "MOBILE_CALL"]:

    print("\nRunning Mobile Call Tests...")
    subprocess.run(
        ["python3", "tests/test_mobile_call_runner.py"]
    )

print("\n================================")
print("ALL TESTS COMPLETED")
print("================================")

subprocess.run(
    ["python3", "generate_html_report.py"]
)
