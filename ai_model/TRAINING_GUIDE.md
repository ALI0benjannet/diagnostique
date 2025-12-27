# Training Configuration Guide

## Dataset Selection

The training script now supports multiple datasets. Edit `train_model.py` to switch:

```python
DATASET_CONFIG = 'new'  # YOLOv11 dataset with 14 classes
# OR
DATASET_CONFIG = 'old'  # Original dataset with 6 classes
```

---

## New Dataset (YOLOv11) - 14 Classes

**Path:** `Dental_XRay_diseaseSegmentation.v1i.yolov11/`

**Classes:**
1. Caries
2. Crown
3. Filling
4. Implant
5. Malaligned
6. Mandibular Canal
7. Missing teeth
8. Periapical lesion
9. Retained root
10. Root Canal Treatment
11. Root Piece
12. croen
13. impacted tooth
14. maxillary sinus

**Training Command:**
```bash
python ai_model/train_model.py
```

**Configuration:**
- Model: YOLOv11n (nano)
- Epochs: 100
- Image Size: 640
- Batch: 16
- Early Stopping: 20 epochs patience

---

## Old Dataset - 6 Classes

**Classes:**
0. BDC-BDR
1. Caries
2. Fractured Teeth
3. Healthy Teeth
4. Impacted teeth
5. Infection

---

## Hardware Recommendations

### CPU Training
- Batch size: 8-16
- Expected time: 4-6 hours for 100 epochs

### GPU Training
Change in `train_model.py`:
```python
device='0'  # Use first GPU
```
- Batch size: 16-32
- Expected time: 30-60 minutes for 100 epochs

---

## After Training

The model will be saved to:
```
ai_model/runs/detect/dental_yolov11/weights/best.pt
```

Update `backend/main.py` and `test_model.py` to use the new model path.
