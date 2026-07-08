import sqlite3
import pandas as pd
import os

conn = sqlite3.connect(
    r"C:\Users\samik\OneDrive\Desktop\nifty100-project1\db\nifty100.db"
)

peer_data = pd.read_sql(
    "SELECT * FROM peer_percentiles",
    conn
)

print(peer_data.head())

os.makedirs("output", exist_ok=True)

writer = pd.ExcelWriter(
    "output/peer_comparison.xlsx",
    engine="openpyxl"
)
# -----------------------------
# Create One Sheet Per Peer Group
# -----------------------------

peer_groups = peer_data["peer_group_name"].dropna().unique()

print("\nPeer Groups Found:")
print(peer_groups)

for group in peer_groups:

    group_df = peer_data[
        peer_data["peer_group_name"] == group
    ].copy()

    sheet_name = str(group)[:31]   # Excel max 31 chars

    group_df.to_excel(
        writer,
        sheet_name=sheet_name,
        index=False
    )
    from openpyxl.styles import PatternFill

green_fill = PatternFill(
    start_color="90EE90",
    end_color="90EE90",
    fill_type="solid"
)

yellow_fill = PatternFill(
    start_color="FFF59D",
    end_color="FFF59D",
    fill_type="solid"
)

red_fill = PatternFill(
    start_color="FFC7CE",
    end_color="FFC7CE",
    fill_type="solid"
)

gold_fill = PatternFill(
    start_color="FFD700",
    end_color="FFD700",
    fill_type="solid"
)

for sheet in writer.book.worksheets:

    headers = [cell.value for cell in sheet[1]]

    # Color percentile columns
    for col in range(1, sheet.max_column + 1):

        if "percentile" in str(headers[col-1]).lower():

            for row in range(2, sheet.max_row + 1):

                cell = sheet.cell(row=row, column=col)

                if isinstance(cell.value, (int, float)):

                    if cell.value >= 0.75:
                        cell.fill = green_fill

                    elif cell.value >= 0.25:
                        cell.fill = yellow_fill

                    else:
                        cell.fill = red_fill

    # Highlight benchmark company
    if "is_benchmark" in headers:

        benchmark_col = headers.index("is_benchmark") + 1

        for row in range(2, sheet.max_row + 1):

            if sheet.cell(row=row, column=benchmark_col).value == 1:

                for col in range(1, sheet.max_column + 1):

                    sheet.cell(row=row, column=col).fill = gold_fill

writer.close()

print("\n✅ peer_comparison.xlsx created successfully!")