import pandas as pd
import os

data_path = "data/raw"
failures = []

for file in os.listdir(data_path):

    if file.endswith(".xlsx"):

        df = pd.read_excel(os.path.join(data_path, file))

        # DQ-01 Empty File Check
        if len(df) == 0:
            failures.append([file, "DQ-01", "CRITICAL", "File is empty"])

        # DQ-02 Duplicate Check
        if df.duplicated().sum() > 0:
            failures.append([file, "DQ-02", "WARNING", "Duplicate rows found"])

        # DQ-03 Null Check
        nulls = df.isnull().sum().sum()

        if nulls > 0:
            failures.append([file, "DQ-03", "WARNING", f"{nulls} null values"])

report = pd.DataFrame(
    failures,
    columns=["file", "rule", "severity", "issue"]
)

os.makedirs("outputs", exist_ok=True)

report.to_csv(
    "outputs/validation_failures.csv",
    index=False
)

print("Validation completed")