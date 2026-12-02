# coding=utf-8
# Copyright 2023 The HuggingFace Inc. team. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Fine-tuning script for Stable Diffusion for text2image with support for LoRA."""
"""
Module Name: data_ingestion.py
Description: Step 1.This data ingestion module takes raw image data from a folder 
and prepares then saves it for the data preprocessing stage.
Author: Nayeli Guzman
Date: August 31, 2026
"""

#Library Imports
import os
from PIL import Image
from pillow_heif import register_heif_opener
register_heif_opener()
import json

SOURCE_DIR = "raw_artwork"
OUTPUT_DIR = "artwork_formatted"
OUTPUT_FORMAT = 'JPEG'
OUTPUT_EXT = '.jpg'




def convert_folder(source_dir: str = SOURCE_DIR, out_dir: str = OUTPUT_DIR) -> list[dict]:
    '''
    Converts raw artwork into .jpg format
    inputs: source directory
    outputs: directory containing the converted artworks in jpg format
             json file containing the conversion log of artwork titles
    '''
    os.makedirs(out_dir, exist_ok=True) #creates directory if it does not exist
    records = []
    for name in os.listdir(source_dir):
        path = os.path.join(source_dir, name)
        if not os.path.isfile(path): #skip anything that is not a regular file
            continue
        if not name.lower().endswith((".heic",".heif",".jpg", ".jpeg", ".png", ".psd", ".bmp", ".gif", ".tiff", ".webp", ".pdf")):
            continue
        try:
            with Image.open(path) as img:
                out_name = os.path.splitext(name)[0] + OUTPUT_EXT
                out_path = os.path.join(out_dir,out_name)
                img.save(out_path,format=OUTPUT_FORMAT)
                records.append({"original_name":name, "converted_name": out_name})
        except Exception as e:
            print(f"Skipped (not a readable image): {name} ({e})")
    with open("conversion_records.json","w") as f:
        json.dump(records,f,indent=2)
    return "Success"


if __name__ == "__main__":
    '''
    Coorindare the execution of the data ingestion module. 
    '''
    result = convert_folder()
    print(result)

 
