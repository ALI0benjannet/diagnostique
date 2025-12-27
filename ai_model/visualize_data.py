import cv2
import os
import random
import matplotlib.pyplot as plt

# Path to your dataset
DATASET_DIR = r"c:\Users\moame\OneDrive\Desktop\diagnostique dentaire\ai_model\Dental OPG XRAY Dataset\Dental OPG (Object Detection)\Original Dataset"

def visualize_random_sample():
    if not os.path.exists(DATASET_DIR):
        print(f"Error: Dataset directory not found at {DATASET_DIR}")
        return

    # Get all image files
    image_files = [f for f in os.listdir(DATASET_DIR) if f.endswith('.jpg') or f.endswith('.png')]
    
    if not image_files:
        print("No images found!")
        return

    # Pick a random image
    img_name = random.choice(image_files)
    img_path = os.path.join(DATASET_DIR, img_name)
    txt_name = os.path.splitext(img_name)[0] + ".txt"
    txt_path = os.path.join(DATASET_DIR, txt_name)

    # Load image
    image = cv2.imread(img_path)
    if image is None:
        print(f"Error: Could not load image at {img_path}")
        return

    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    h, w, _ = image.shape

    print(f"Visualizing: {img_name}")

    if os.path.exists(txt_path):
        with open(txt_path, 'r') as f:
            lines = f.readlines()
            
        for line in lines:
            parts = line.strip().split()
            if len(parts) < 5:
                continue
            
            try:
                class_id = int(parts[0])
                x_center, y_center, width, height = map(float, parts[1:])
            except ValueError:
                print(f"Skipping invalid line in {txt_name}: {line.strip()}")
                continue
            
            # Convert YOLO format (normalized) to pixel coordinates
            x1 = int((x_center - width / 2) * w)
            y1 = int((y_center - height / 2) * h)
            x2 = int((x_center + width / 2) * w)
            y2 = int((y_center + height / 2) * h)
            
            # Draw rectangle
            cv2.rectangle(image, (x1, y1), (x2, y2), (255, 0, 0), 2)
            cv2.putText(image, f"Class {class_id}", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
    else:
        print("No label file found for this image.")

    # Show image using matplotlib
    plt.figure(figsize=(12, 8))
    plt.imshow(image)
    plt.axis('off')
    plt.title(f"Sample: {img_name}")
    plt.show()

if __name__ == "__main__":
    visualize_random_sample()
