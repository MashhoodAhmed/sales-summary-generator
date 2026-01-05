import os
import pandas as pd

folder_location = input("Enter the folder location: ")
output_file = os.path.join(folder_location, "sales_summary.xlsx")

dataframes = []

for item in os.listdir(folder_location):
    file_path = os.path.join(folder_location, item)

    if os.path.isdir(file_path):
        continue

    filename, extension = os.path.splitext(item)

    if extension.lower() == ".csv":
        df = pd.read_csv(file_path)

        df["Revenue"] = df["Quantity"] * df["Unit price"]
        df["Branch"] = filename.split("_")[0]

        dataframes.append(df)

combined = pd.concat(dataframes, ignore_index=True)

summary = (
    combined
    .groupby("Branch", as_index=False)["Revenue"]
    .sum()
    .rename(columns={"Revenue": "Total Revenue"})
)

grand_total = pd.DataFrame({
    "Branch": ["Grand Total"],
    "Total Revenue": [summary["Total Revenue"].sum()]
})

summary = pd.concat([summary, grand_total], ignore_index=True)

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    combined.to_excel(writer, sheet_name="Combined_Data", index=False)
    summary.to_excel(writer, sheet_name="Summary", index=False)

print("sales_summary.xlsx generated successfully.")
