"""
Module Name: data_preprocessing.py
Description: Step 2. This data preprocessing module takes .jpg files from the ingestion layer
and converts them to the correct format (RGB) and size for downstream training.
Author: Nayeli Guzman
Date: August 31, 2026
"""
import os
from PIL import Image
import json

SOURCE_DIR = "../data_ingestion/artwork_formatted"
OUTPUT_DIR = "artwork_preprocessed"
VALID_EXTENSIONS= (".heic",".heif",".jpg", ".jpeg", ".png", ".psd", ".bmp", ".gif", ".tiff", ".webp", ".pdf")

def convert_size(image: Image.Image, size: tuple[int, int] = (512, 512)) -> Image.Image:
    '''
    Converts the original size of the image to input size and returns the center cropped resized image.
    inputs: image, new size
    outputs: image resized and center cropped
             size log with original size -> converted size
    '''
    original_size = image.size
    with open("size_log.txt","a") as f:
        f.write(f"Original size: {original_size} -> Resized to: {size}\n")

    # Resize so the shorter side matches target, preserving aspect ratio
    target_w, target_h = size
    scale = max(target_w / image.width, target_h / image.height)
    new_w, new_h = round(image.width * scale), round(image.height * scale)
    resized = image.resize((new_w, new_h), Image.LANCZOS)

    # Center-crop to target size
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    cropped = resized.crop((left, top, left + target_w, top + target_h))

    return cropped

def ensure_output_dir(out_dir: str = OUTPUT_DIR) -> str:
    '''
    Creates the output directory if it does not already exist.
    inputs: output directory path
    outputs: the same path, guaranteed to exist
    '''
    os.makedirs(out_dir, exist_ok=True)
    return out_dir

def save_image(image: Image.Image, out_dir: str, name: str) -> dict:
    '''
    Saves a processed image into out_dir as a .jpg and returns a record
    of the original name -> converted name.
    inputs: image to save, output directory, original file name
    outputs: dict record {"original_name": ..., "converted_name": ...}
    '''
    out_name = os.path.splitext(name)[0] + ".jpg"
    out_path = os.path.join(out_dir, out_name)
    image.save(out_path, format="JPEG")
    return {"original_name": name, "converted_name": out_name}

def transform_and_save(source_dir: str = SOURCE_DIR, out_dir: str = OUTPUT_DIR) -> list[dict]:
    '''
    Walks source_dir, converts each valid image to RGB, resizes/center-crops it,
    and saves it into out_dir. Records original -> converted filenames.
    inputs: source directory, output directory
    outputs: list of {"original_name": ..., "converted_name": ...} records
             also written to conversion_records.json
    '''
    ensure_output_dir(out_dir)
    records = []

    for name in os.listdir(source_dir):
        path = os.path.join(source_dir, name)
        if not os.path.isfile(path):
            continue
        if not name.lower().endswith(VALID_EXTENSIONS):
            continue
        try:
            with Image.open(path) as img:
                img = img.convert("RGB")
                img = convert_size(img)
                record = save_image(img, out_dir, name)
                records.append(record)
        except Exception as e:
            print(f"Skipped (not a readable image): {name} ({e})")
    return records

if __name__ == "__main__":
    results = transform_and_save()
    print(f"Processed {len(results)} images.")
