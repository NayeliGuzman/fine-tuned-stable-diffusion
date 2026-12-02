# fine-tuned-diffusion-model

This project was created for fine-tuning a stable diffusion model using LoRA, where the model learns a unique artistic style. I used my personal artwork in this project. This project pipeline is modular and although each layer is independent, it requires data output from the previous layer. Run each layer according to the sequence shown in project structure. <br>
This project is now used as part of the AI Building and Machine Learning Foundations course for Firme Coding. <br>
**Author Name:** Nayeli Guzman, Firme Coding Instructor

## Project structure

```
fine-tuned-diffusion-model/
├── data_ingestion/
│   └── raw_artwork/ 
|        └── <Your image files here>
│   └──captioning_metadata/ 
│      └── metadata.py   
│      └── metadata.csv 
│   └── data_ingestion.py
├── data_preprocessing/    
│   └── data_preprocessing.py 
├── training/   
│   └── copy_dataset_local.py
|   └── artwork_preprocessed/ 
|       └── <Your final training data will appear here> 
└──          
```
## Gather your artworks and metadata

**Location:** `raw_artwork/`<br>
Place your raw artwork files into this folder <br>
**Location:** `captioning_metadata/` <br>
Place your metadata.csv file here <br>

---

## Data Ingestion Layer

**Location:** `data_ingestion/`

**Purpose:** Open a local folder of artwork images (mixed file types, check each file, and convert everything to one consistent image format. Artwork image files should be in the format `<title of the artwork>.ext` (e.g. "Portrait of Gatillo.png").

**Script:** `data_ingestion.py`

### What it does
- Opens a source folder (default: `raw_artwork/`)
- Checks each file:
  - Skips anything that isn't a file (e.g. subfolders)
  - Skips anything that isn't a recognized image extension
  - Skips files that fail to open as images and produces a message
  - Writes converted images to `artwork_formatted/`.
  - Generates `converstion_records.json` to check which files converted properly.

### Requirements
See `requirements.txt`:
```
Pillow
pillow-heif
```

### Usage
```bash
python3 data_ingestion.py
```

### Notes 
- HEIC/HEIF support requires `pillow-heif` (`register_heif_opener()` is
  called at import time)

---

## Data Preprocessing Layer

**Location:** `data_preprocessing/`

**Purpose:** To prepare data for the fine-tuning training stage by converting it to RGB and 
resizing it appopriately. 

**Script:** `data_preprocessing.py`

### What it does
- Opens a folder from the previous layer: `data_ingestion/artwork_formatted`
- Converts each vaid image to RGB, resizes/center-crops it, and saves it into out_dir. 
- Records original -> converted filenames into `size_log.txt`.
    

### Requirements
See `requirements.txt`:
```
Pillow
```

### Usage
```bash
python3 data_preprocessing.py
```

### Notes 
- Center-crop was chosen over padding to avoid the model learning
  artificial black borders as part of the style
- Aspect ratio bucketing (per-image native ratios instead of one fixed
  square size) was considered but not used — more complex than needed
  at this stage

---

## Captioning Metadata Layer
**Location:** `captioning_metadata/`

**Purpose:** To convert a file, `metadata.csv` containing the titles and captions for each 
artwork into a `metadata.jsonl` file to be used in the training stage. 

**Script:** `metadata.py`

### What it does
- Check which titles were converted in the data ingestion step.
- Opens `metadata.csv` and converts it into `metadata.jsonl`.
    

### Requirements
None


### Usage
```bash
python3 metadata.py
```

### Notes on the Metadata

- The `.csv` file should contain two columns: title of the art work and captions to describe the artwork. The header row is ignored during conversion of the file so the columns can be named arbitrarily.

- Caption format: "a gouache painting in the style of cngc, of a woman with long hair, gazing into a fire pit, wearing a necklace". In this example "cngc" is the identifier. 

-  Since the artworks contained various mediums (i.e. oil, acrylic, gouache, and chalk pastel) and techniques (i.e. drawing and painting), the captions also reflected the mixed mediums across training images. 

- The `metadata.jsonl` file is created in this format:
{"file_name": "A portrait of Gatillo.jpg", "text": "A gouache painting in the style of cngc, of a white cat"}

- There are various resources the describe how to properly format the caption to help the model learn the correctly. We are trying to teach the model a style. During inference, we must also prompt the model in the same format as the captions it was trained on.

---
## Training Layer
**Location:** `training/`

**Purpose:** Gathers the training data and metadata to be used for fine tuning.

**Script:** `copy_dataset_local.py`

### What it does
- Opens the `data_preprocessing/artwork_preprocessed` folder and copies it locally, 
then copies `captioning_metadata/metadata.jsonl` inside of `artwork_preprocessed`. 
    

### Requirements
None



### Usage
```bash
python3 copy_dataset_local.py
```

### Notes

# Key Takeaways:
1. For best results, train the model on a specific medium only. For example all oil paintings by the same artist, not various mediums used by the same artist. Both will still work.
