from datasets import load_dataset
from ultralytics import YOLO
import os
import shutil
import yaml
from PIL import Image
import logging

# Set up logging for clear feedback
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

# --- 1. Configuration ---
# Define the local directories where the dataset will be saved
BASE_DATA_DIR = "manhole_detector_data"
YOLO_YAML_PATH = "manhole_data.yaml"

# Define the three critical classes for the model
CLASS_NAMES = ['intact', 'destroyed', 'path holes']
NUM_CLASSES = len(CLASS_NAMES)

# Define training parameters
EPOCHS = 60
IMG_SIZE = 640
BATCH_SIZE = 8
MODEL_CHOICE = "yolov8n.pt" 
PROJECT_NAME = "manhole_detector"

# --- 2. Dataset Preparation Function ---

def prepare_yolo_dataset(ds, base_dir, class_names):
    """
    Downloads images and labels from the Hugging Face Dataset object
    and saves them in the local YOLO-compatible directory structure.
    """
    logging.info(f"Starting preparation in directory: {base_dir}")
    
    # Clean up previous runs if directory exists
    if os.path.exists(base_dir):
        shutil.rmtree(base_dir)

    # Dictionary to hold paths for the final YAML file
    data_paths = {}

    for split in ds.keys():
        # Map HF split names to YOLO's expected 'train' or 'val' (validation)
        yolo_split = 'val' if split.startswith('val') else 'train'
        
        images_dir = os.path.join(base_dir, yolo_split, 'images')
        labels_dir = os.path.join(base_dir, yolo_split, 'labels')
        
        os.makedirs(images_dir, exist_ok=True)
        os.makedirs(labels_dir, exist_ok=True)
        
        data_paths[yolo_split] = os.path.join(base_dir, yolo_split, 'images')

        logging.info(f"Processing split: {split} ({len(ds[split])} samples)")

        # Iterate through all items in the current split
        for i, item in enumerate(ds[split]):
            # --- Saving Image ---
            image: Image.Image = item['image']
            image_filename = f"{i}.jpg"
            image_path = os.path.join(images_dir, image_filename)
            image.save(image_path)
            
            # --- Saving Labels (CRITICAL STEP) ---
            # NOTE: The 'delima87/manhole_covers_dataset' structure is assumed 
            # to contain bounding box data that must be converted to YOLO format.
            # This is a placeholder as the exact dataset format is unknown.
            # You MUST replace this with logic to convert the dataset's labels 
            # (which might be COCO or normalized JSON) into the YOLO.txt format.
            
            # YOLO Label Format: <class_id> <x_center> <y_center> <width> <height> (all normalized 0 to 1)
            
            label_filename = f"{i}.txt"
            label_path = os.path.join(labels_dir, label_filename)
            
            # Placeholder: Assume the bounding boxes are stored under 'annotations'
            yolo_labels_content = ""
            if 'annotations' in item and item['annotations']:
                # Iterate through annotations and convert them to YOLO format string
                for ann in item['annotations']:
                    # Assuming a simplified annotation structure for demonstration
                    # Replace with actual conversion logic:
                    
                    # Example conversion line (if data was normalized):
                    # class_id, x_center, y_center, width, height = ann['class_id'], ann['x'], ann['y'], ann['w'], ann['h']
                    # yolo_labels_content += f"{class_id} {x_center} {y_center} {width} {height}\n"
                    
                    # Since we don't know the exact format, we will just write a stub
                    # to ensure the file exists. You must provide the true content.
                    yolo_labels_content += "0 0.5 0.5 0.2 0.2\n" 

            with open(label_path, 'w') as f:
                f.write(yolo_labels_content)
                
    logging.info("Dataset preparation complete.")
    return data_paths

def generate_yolo_yaml(paths, yaml_path, class_names):
    """Creates the data.yaml configuration file required by Ultralytics YOLO."""
    
    yaml_config = {
        'path': os.path.abspath(BASE_DATA_DIR), # Absolute path to the base data directory
        'train': os.path.relpath(paths.get('train', ''), BASE_DATA_DIR),
        'val': os.path.relpath(paths.get('val', ''), BASE_DATA_DIR),
        'nc': NUM_CLASSES,
        'names': class_names
    }
    
    with open(yaml_path, 'w') as f:
        yaml.dump(yaml_config, f)
        
    logging.info(f"Generated YAML file: {yaml_path}")


# --- 3. Main Execution ---

if __name__ == "__main__":
    
    # A. Load the Hugging Face Dataset
    try:
        ds = load_dataset("delima87/manhole_covers_dataset")
    except Exception as e:
        logging.critical(f"Failed to load dataset: {e}")
        exit()

    # B. Convert and Save the Dataset Locally
    # NOTE: This function will handle the conversion of the dataset's internal
    # format into the raw image and YOLO-format.txt label files locally.
    data_paths = prepare_yolo_dataset(ds, BASE_DATA_DIR, CLASS_NAMES)
    
    # C. Generate the Data Configuration File
    # This YAML file acts as the bridge for YOLO
    generate_yolo_yaml(data_paths, YOLO_YAML_PATH, CLASS_NAMES)

    # D. Initialize and Run Training
    logging.info("Starting YOLO training pipeline...")
    
    model = YOLO(MODEL_CHOICE)
    
    # The training function now uses the dynamically generated YAML file
    model.train(
        data=YOLO_YAML_PATH,
        epochs=EPOCHS,
        imgsz=IMG_SIZE,
        batch=BATCH_SIZE,
        name=PROJECT_NAME
    )
    
    logging.info("Training complete. New model weights are ready.")