from ultralytics import YOLO  # type: ignore
import os
import glob

# Script/project directories
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)

# Configuration
# Switch between datasets by changing DATASET_CONFIG
DATASETS = {
    # legacy/local dataset (if you have dataset.yaml at repo root)
    'old': os.path.join(SCRIPT_DIR, "dataset.yaml"),
    # expected dataset packaged with this project
    'new': os.path.join(SCRIPT_DIR, "Dental_XRay_diseaseSegmentation.v1i.yolov11", "data.yaml"),
}

# Select which dataset to use
DATASET_CONFIG = 'new'  # Change to 'old' to use the previous dataset
YAML_PATH = DATASETS.get(DATASET_CONFIG)

def train_model():
    global YAML_PATH
    print(f"Training with dataset: {DATASET_CONFIG}")
    print(f"Dataset path: {YAML_PATH}")
    
    # If the configured YAML_PATH doesn't exist, try to find a data.yaml/dataset.yaml in the repo
    if not YAML_PATH or not os.path.exists(YAML_PATH):
        print(f"Dataset path '{YAML_PATH}' not found. Searching for 'data.yaml' or 'dataset.yaml' under {SCRIPT_DIR}...")
        candidates = glob.glob(os.path.join(SCRIPT_DIR, '**', 'data.yaml'), recursive=True) + glob.glob(os.path.join(SCRIPT_DIR, '**', 'dataset.yaml'), recursive=True)
        if candidates:
            YAML_PATH = candidates[0]
            print(f"Found dataset config: {YAML_PATH}")
        else:
            print("ERROR: No dataset YAML found. Please update `DATASETS` or set `DATASET_CONFIG` to a valid entry.")
            return
    # Load YOLOv11 model (nano version for speed, use 's', 'm', 'l', or 'x' for better accuracy)
    # For YOLOv11: yolo11n.pt, yolo11s.pt, yolo11m.pt, yolo11l.pt, yolo11x.pt
    model = YOLO('yolo11n.pt')  # Using YOLOv11 nano model

    # Train the model
    results = model.train(
        data=YAML_PATH,
        epochs=100,         # Increased epochs for better training
        imgsz=640,          # Image size
        batch=16,           # Batch size (reduce to 8 if memory issues)
        name='dental_yolov11', # Name of the project folder
        device='cpu',       # Use '0' for GPU if you have NVIDIA CUDA, else 'cpu'
        patience=20,        # Early stopping patience
        save=True,          # Save checkpoints
        plots=True,         # Save training plots
        cache=False,        # Cache images for faster training (set True if enough RAM)
        workers=4,          # Number of dataloader workers
    )
    
    print("\n" + "="*60)
    print("Training finished!")
    print("="*60)  

    # Train the model
    results = model.train(
        data=YAML_PATH,
        epochs=50,          # Number of training epochs
        imgsz=640,          # Image size
        batch=16,           # Batch size
        name='dental_model', # Name of the project folder
        device='cpu'        # Use '0' for GPU if you have NVIDIA CUDA, else 'cpu'
    )
    
    print("="*60)
    
    # Retrieve save directory safely
    save_dir = getattr(results, 'save_dir', None)
    
    if save_dir is None:
        trainer = getattr(model, 'trainer', None)
        if trainer:
            save_dir = getattr(trainer, 'save_dir', None)
        
    if save_dir:
        print(f"\nBest model saved at: {save_dir}")
        print(f"Model weights: {save_dir}/weights/best.pt")
    else:
        print("Check the 'runs/detect/dental_yolov11' folder for your results.")
    
    print("\nTo test the model, update the MODEL_PATH in test_model.py to:")
    print(f"runs/detect/dental_yolov11/weights/best.pt")

if __name__ == "__main__":
    train_model()
