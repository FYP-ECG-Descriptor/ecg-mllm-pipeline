# import pandas as pd
# import ast

# # Load the CSVs
# csv1 = pd.read_csv("Dataset_For_Training/records100/scp_statements.csv")
# csv2 = pd.read_csv("Dataset_For_Training/records100/Main_description.csv")

# # Strip spaces from column names (helps avoid KeyError)
# csv1.columns = csv1.columns.str.strip()
# csv2.columns = csv2.columns.str.strip()

# # Function to extract matching description_response from csv1 for each scp_codes row
# def merge_descriptions(row, csv1_df):
#     """
#     row: a row from csv2
#     csv1_df: full csv1 dataframe
#     """
#     merged_paragraphs = []

#     # Add 'reports' from csv2 first if present
#     report_text = str(row.get("report", "")).strip()
#     if report_text:
#         merged_paragraphs.append(report_text)

#     # Parse the scp_codes dictionary
#     try:
#         scp_dict = ast.literal_eval(row["scp_codes"])
#     except:
#         scp_dict = {}

#     # Iterate over all keys (ignore values)
#     for scp_key in scp_dict.keys():
#         # Match 'Unnamed: 0' column in csv1
#         matching_rows = csv1_df[csv1_df["Unnamed: 0"] == scp_key]
#         for _, r in matching_rows.iterrows():
#             desc = r.get("description_response", "")
#             if desc:
#                 merged_paragraphs.append(desc.strip())

#     # Join all paragraphs with </p>
#     final_description = "</p>".join(merged_paragraphs)
#     return final_description

# # Apply function to csv2
# csv2["description"] = csv2.apply(lambda row: merge_descriptions(row, csv1), axis=1)

# # Keep only necessary columns
# final_df = csv2[["description", "filename_lr"]].copy()  # filename_lr as image path
# final_df = final_df.rename(columns={"filename_lr": "image_path"})

# # Save final CSV
# final_df.to_csv("final_ecg_dataset.csv", index=False)
# print("Final CSV saved to final_ecg_dataset.csv")


import pandas as pd

# Load your CSV
csv2 = pd.read_csv("final_ecg_dataset.csv")

# Get the number of rows
num_rows = len(csv2)
print(f"Number of rows: {num_rows}")
