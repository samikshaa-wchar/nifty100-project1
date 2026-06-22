import pandas as pd
import os

audit = []

for file in os.listdir("data/raw"):

    if file.endswith(".xlsx"):

        df = pd.read_excel(
            os.path.join("data/raw", file)
        )

        audit.append({
            "file": file,
            "rows": len(df),
            "columns": len(df.columns)
        })

audit_df = pd.DataFrame(audit)

os.makedirs("outputs", exist_ok=True)

audit_df.to_csv(
    "outputs/load_audit.csv",
    index=False
)

print("load_audit.csv created")