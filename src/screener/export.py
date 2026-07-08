import os
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill


def export_to_excel(presets):

    # Create output folder
    os.makedirs("output", exist_ok=True)

    output_file = "output/screener_output.xlsx"

    # Step 1: Write all preset sheets
    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

        for sheet_name, dataframe in presets.items():

            dataframe.to_excel(
                writer,
                sheet_name=sheet_name,
                index=False
            )

    # Step 2: Open workbook after it has been saved
    wb = load_workbook(output_file)

    green_fill = PatternFill(
        start_color="90EE90",
        end_color="90EE90",
        fill_type="solid"
    )

    red_fill = PatternFill(
        start_color="FFC7CE",
        end_color="FFC7CE",
        fill_type="solid"
    )

    # Step 3: Apply colors
    for sheet in wb.sheetnames:

        ws = wb[sheet]

        # Last column = Composite Score
        for row in ws.iter_rows(min_row=2):

            score = row[-1].value

            if isinstance(score, (int, float)):

                if score >= 70:
                    row[-1].fill = green_fill
                else:
                    row[-1].fill = red_fill

    # Step 4: Save workbook
    wb.save(output_file)

    print("\n===================================")
    print(" Excel Export Successful")
    print(" File Saved:", output_file)
    print("===================================")