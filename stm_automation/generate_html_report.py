import pandas as pd
import os

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

ENV_NAME = os.environ.get(
    "STM_ENV",
    "sapura"
)

csv_file = os.path.join(
    BASE_DIR,
    "reports",
    f"{ENV_NAME}_master_report.csv"
)

html_file = os.path.join(
    BASE_DIR,
    "reports",
    f"{ENV_NAME}_index.html"
)

df = pd.read_csv(csv_file)

total = len(df)

passed = len(df[df["status"] == "PASS"])
failed = len(df[df["status"] == "FAIL"])

html = f"""
<html>
<head>
<title>STM Automation Report</title>
<style>
body {{
    font-family: Arial;
    margin: 20px;
}}
.pass {{
    color: green;
    font-weight: bold;
}}
.fail {{
    color: red;
    font-weight: bold;
}}
table {{
    border-collapse: collapse;
    width: 100%;
}}
th, td {{
    border: 1px solid #ddd;
    padding: 8px;
}}
th {{
    background-color: #f2f2f2;
}}
</style>
</head>

<body>

<h1>STM Automation Report - {ENV_NAME}</h1>
<h2>Environment: {ENV_NAME}</h2>

<h2>Execution Summary</h2>

<ul>
<li>Total: {total}</li>
<li class="pass">PASS: {passed}</li>
<li class="fail">FAIL: {failed}</li>
</ul>

<h2>Test Results</h2>

{df.to_html(index=False)}

</body>
</html>
"""

with open(html_file, "w") as f:
    f.write(html)

print(f"HTML report generated: {html_file}")
import shutil

shutil.copy(
    html_file,
    os.path.join(
        BASE_DIR,
        "reports",
        "index.html"
    )
)
