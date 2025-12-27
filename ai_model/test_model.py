from ultralytics.models import YOLO
import os
import glob
import random
import cv2
import matplotlib.pyplot as plt
import sys

# Define paths
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)

# Default preferred model path (most recent YOLOv11 run)
DEFAULT_MODEL_PATH = os.path.join(PROJECT_ROOT, "ai_model", "runs", "detect", "dental_yolov115", "weights", "best.pt")

# Allow overriding model path via env var `MODEL_PATH` or `TEST_MODEL_PATH`
MODEL_PATH = os.environ.get("MODEL_PATH") or os.environ.get("TEST_MODEL_PATH")

if not MODEL_PATH:
    # Try some likely locations (fallbacks)
    POSSIBLE_MODEL_PATHS = [
        DEFAULT_MODEL_PATH,
        os.path.join(SCRIPT_DIR, "runs", "detect", "dental_model", "weights", "best.pt"),
        os.path.join(PROJECT_ROOT, "ai_model", "runs", "detect", "dental_model", "weights", "best.pt"),
        os.path.join(os.getcwd(), "runs", "detect", "dental_model", "weights", "best.pt"),
    ]

    for path in POSSIBLE_MODEL_PATHS:
        if os.path.exists(path):
            MODEL_PATH = path
            break

# Path to test images (dataset included in the repository)
TEST_IMAGES_DIR = r"E:\Diagnostique_Dentaire\ai_model\Dental OPG XRAY Dataset\Dental OPG (Object Detection)\Augmented Dataset\test\images"

def test_model():
    global MODEL_PATH
    
    print("--- Dental Model Testing Script ---")
    
    if MODEL_PATH:
        print(f"Loading trained model from: {MODEL_PATH}")
        model = YOLO(MODEL_PATH)
    else:
        print("WARNING: Trained model 'best.pt' not found.")
        print("Checked locations:")
        for p in POSSIBLE_MODEL_PATHS:
            print(f" - {p}")
        print("\nUsing standard YOLOv8n model for demonstration (will not detect dental issues correctly).")
        print("Please run 'python scripts/train_model.py' first to train your custom model.")
        try:
            model = YOLO('yolov8n.pt')
        except Exception as e:
            print(f"Error loading YOLOv8n: {e}")
            return

    # Get test images
    if not os.path.exists(TEST_IMAGES_DIR):
        print(f"Error: Test image directory not found: {TEST_IMAGES_DIR}")
        return

    images = glob.glob(os.path.join(TEST_IMAGES_DIR, "*.jpg"))
    if not images:
        print(f"No .jpg images found in {TEST_IMAGES_DIR}")
        return

    # Pick a random image
    img_path = random.choice(images)
    print(f"Testing on image: {img_path}")

    try:
        # Run inference
        # conf=0.4: Only show predictions with >40% confidence to reduce clutter
        # iou=0.5: Remove overlapping boxes for the same object (Non-Maximum Suppression)
        results = model(img_path, conf=0.4, iou=0.5)

        # Define class names for display (custom mapping)
        class_names = {
            0: "BDC-BDR",
            1: "Caries",
            2: "Fractured Teeth",
            3: "Healthy Teeth",
            4: "Impacted teeth",
            5: "Infection"
        }

        # Show results
        for result in results:
            # Merge custom names with any existing names from the model
            existing_names = {} if getattr(result, 'names', None) is None else dict(result.names)
            # Ensure integer keys
            merged = {int(k): v for k, v in existing_names.items()}
            # Overlay our custom short mapping
            for k, v in class_names.items():
                merged[int(k)] = v
            # Fill any missing indices detected in boxes with a default label to avoid KeyError
            if hasattr(result, 'boxes') and result.boxes is not None:
                try:
                    for box in result.boxes:
                        cls_idx = int(box.cls[0])
                        if cls_idx not in merged:
                            merged[cls_idx] = f"class_{cls_idx}"
                except Exception:
                    pass

            result.names = merged
            
            # Plot the result (returns a numpy array)
            # line_width=1: Thinner boxes
            # font_size=10: Smaller text (adjust as needed)
            im_array = result.plot(line_width=1, font_size=10)
            
            # Show using matplotlib
            plt.figure(figsize=(12, 8))
            plt.imshow(cv2.cvtColor(im_array, cv2.COLOR_BGR2RGB))
            plt.axis('off')
            plt.title(f"Prediction Result: {os.path.basename(img_path)}")
            plt.show()
            print("Displaying result...")

    except Exception as e:
        print(f"An error occurred during inference or display: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_model()
