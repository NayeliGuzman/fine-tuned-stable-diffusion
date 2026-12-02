"""
Module Name: metadata.py
Description: 
Step 3. Builds a JSONL captions file (one JSON object per line, {"file_name": ..., "text": ...})
from a CSV of (file name without extension, text description), validated against
the conversion_records.json log to make sure each referenced file actually exists
in the converted dataset. This step is done after preprocessing and ingestion. 

Author: Nayeli Guzman
Date: September 1, 2026
"""

import csv
import json
import os

# Global variables to update
CSV_PATH = "metadata.csv"
CONVERSION_LOG_PATH = "../conversion_records.json"
OUTPUT_JSONL_PATH = "metadata.jsonl"


def load_converted_names(conversion_log_path: str = CONVERSION_LOG_PATH) -> set:
    '''
    Loads the conversion log and returns the set of all converted_name values,
    used to validate that CSV entries correspond to real converted files.
    inputs: path to conversion_records.json
    outputs: set of converted file names 
    '''
    with open(conversion_log_path, "r") as f:
        records = json.load(f)
    return {record["converted_name"] for record in records}


def read_captions_csv(csv_path: str = CSV_PATH) -> list[dict]:
    '''
    Reads the captions CSV, where each row is (file name without extension, text
    description), and returns them as file_name/text pairs with ".jpg" appended.
    inputs: path to the .csv file containing the captions
    outputs: list of {"file_name": ..., "text": ...} dicts
    '''
    entries = []
    with open(csv_path, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader,None) # skip the first row (header)
        for row in reader:
            if not row or len(row) < 2:
                continue
            name_without_ext, text = row[0].strip(), row[1].strip()
            if not name_without_ext:
                continue
            file_name = name_without_ext + ".jpg"
            entries.append({"file_name": file_name, "text": text})
    return entries


def build_jsonl(
    csv_path: str = CSV_PATH,
    conversion_log_path: str = CONVERSION_LOG_PATH,
    output_jsonl_path: str = OUTPUT_JSONL_PATH,
) -> list[dict]:
    '''
    Cross-checks each CSV entry against the set of converted file names, writes
    the valid entries to a JSONL file (one JSON object per line), and prints a
    warning for any entry that doesn't match a known converted file.
    inputs: path to captions CSV, path to conversion_records.json, output JSONL path
    outputs: list of entries that were written to the JSONL file
    '''
    converted_names = load_converted_names(conversion_log_path)
    entries = read_captions_csv(csv_path)

    written = []
    with open(output_jsonl_path, "w", encoding="utf-8") as f:
        for entry in entries:
            if entry["file_name"] not in converted_names:
                print(f"Warning: '{entry['file_name']}' not found in conversion log, skipping.")
                continue
            f.write(json.dumps(entry) + "\n")
            written.append(entry)

    return written


if __name__ == "__main__":
    results = build_jsonl()
    print(f"Wrote {len(results)} entries to {OUTPUT_JSONL_PATH}")