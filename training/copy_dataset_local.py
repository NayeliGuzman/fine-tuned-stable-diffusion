"""
Module: copy_dataset_local.py
Description: Step 4. Copies the JSONL captions file and the images folder from two separate
source directories into the local directory where this script lives.
Author: Nayeli Guzman
"""

import os
import shutil

# Global variables to update
JSONL_SOURCE_PATH = "../data_ingestion/captioning_metadata/metadata.jsonl"
IMAGES_SOURCE_DIR = "../data_preprocessing/artwork_preprocessed"
LOCAL_DIR = os.path.dirname(os.path.abspath(__file__))
TRAINING_DATA_DIR = os.path.join(LOCAL_DIR,"artwork_preprocessed" )

def copy_jsonl(source_path: str = JSONL_SOURCE_PATH, dest_dir: str = TRAINING_DATA_DIR) -> str:
    '''
    Copies the JSONL captions file into the same folder as the images.
    inputs: source path to the .jsonl file, destination directory
    outputs: path to the copied file
    '''
    dest_path = os.path.join(dest_dir, os.path.basename(source_path))
    shutil.copy2(source_path, dest_path)
    return dest_path


def copy_images_folder(source_dir: str = IMAGES_SOURCE_DIR, dest_dir: str = LOCAL_DIR) -> str:
    '''
    Copies the images folder (and its contents) into dest_dir.
    inputs: source images directory, destination directory
    outputs: path to the copied folder
    '''
    dest_path = os.path.join(dest_dir, os.path.basename(source_dir.rstrip("/")))
    shutil.copytree(source_dir, dest_path, dirs_exist_ok=True)
    return dest_path

def move_jsonl():
    '''
    Moves the jsonl file to the preprocessed artworks folder
    '''


if __name__ == "__main__":
    images_dest = copy_images_folder()
    jsonl_dest = copy_jsonl()
