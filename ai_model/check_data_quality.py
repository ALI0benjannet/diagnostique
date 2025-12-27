import os
import glob

DATASET_DIR = r"c:\Users\moame\OneDrive\Desktop\diagnostique dentaire\ai_model\Dental OPG XRAY Dataset\Dental OPG (Object Detection)\Original Dataset"

def check_data_quality():
    print(f"Checking data in: {DATASET_DIR}")
    
    jpg_files = glob.glob(os.path.join(DATASET_DIR, "*.jpg"))
    txt_files = glob.glob(os.path.join(DATASET_DIR, "*.txt"))
    
    print(f"Found {len(jpg_files)} images.")
    print(f"Found {len(txt_files)} label files.")
    
    # Check for missing pairs
    missing_labels = []
    for img_path in jpg_files:
        base_name = os.path.splitext(os.path.basename(img_path))[0]
        txt_path = os.path.join(DATASET_DIR, base_name + ".txt")
        if not os.path.exists(txt_path):
            missing_labels.append(base_name)
            
    if missing_labels:
        print(f"\nWARNING: {len(missing_labels)} images are missing label files:")
        # print(missing_labels[:10]) # Print first 10
    else:
        print("\nAll images have corresponding label files.")

    # Check label content
    empty_files = []
    invalid_coords = []
    class_counts = {}

    for txt_path in txt_files:
        with open(txt_path, 'r') as f:
            lines = f.readlines()
            
        if not lines:
            empty_files.append(os.path.basename(txt_path))
            continue
            
        for line in lines:
            parts = line.strip().split()
            if len(parts) != 5:
                continue
                
            cls = parts[0]
            coords = list(map(float, parts[1:]))
            
            class_counts[cls] = class_counts.get(cls, 0) + 1
            
            # Check normalization
            if any(c < 0 or c > 1 for c in coords):
                invalid_coords.append(os.path.basename(txt_path))

    print(f"\nQuality Report:")
    print(f"- Empty label files: {len(empty_files)}")
    print(f"- Files with invalid coordinates (>1 or <0): {len(invalid_coords)}")
    
    print(f"\nClass Distribution:")
    for cls, count in sorted(class_counts.items()):
        print(f"  Class {cls}: {count} instances")

if __name__ == "__main__":
    check_data_quality()
